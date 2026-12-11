"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules. Each returns {"flag", "type", "evidence"}. ----

#
# Thresholds below come from audit_plan.md and were checked against the six lots of this
# pre-label model (numbers in ket-qua/script_note.md). "Normal" values are the medians of the
# lots that no rule flags; a lot is flagged only when it sits clearly outside them.

MIN_BOXES = 20          # a class needs this many boxes in the lot before a lot rule judges it
# Natural offset of the model: median (box base - local ground) per class on unflagged lots
NORMAL_BASE_GROUND = {"Car": 0.08, "Cyclist": 0.12}
BASE_GROUND_TOL = 0.25  # flag L-Z when the median offset moves more than this from normal
# Typical Car size (l, w, h) on README VF labels, and what this model gives on unflagged lots
REF_SIZE_CAR = (4.42, 1.80, 1.55)
MODEL_SIZE_CAR = (4.03, 1.73, 1.50)
SCALE_RANGE = (0.87, 1.10)   # geometric-mean Car size / REF_SIZE_CAR outside this -> L-SIZE
MIN_INSIDE_TABLE = 0.30      # share of a class inside Table 4.3 below this -> L-SIZE
XY_TOL = 0.20                # fitted planar shift (m) above this -> L-XY
CYC_FLIP_MAX = 0.70          # share of Cyclists reversed vs nearest parallel Car (<= 8 m)
LANE_MAX = {"Car": 0.60, "Cyclist": 0.75}  # share following the "wrong" lane convention


def median3(values):
    return round(statistics.median(values), 3)


def yaw_diff(a, b):
    """Absolute heading difference in radians, 0..pi (pi = opposite direction)."""
    return abs((a - b + math.pi) % math.tau - math.pi)


def batch_rule_base(lot, ctx):
    """L-Z: median (box base - ground around the box) per class, against the model's normal offset.

    Also reports the median base against README REF_BASE. Ground comes from the LiDAR ring around
    each box, so a lot driving uphill does not fool the rule the way a fixed reference would.
    """
    evidence, flag, shifts = {}, False, []
    for cls, ref in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < 5:
            continue
        evidence[f"median_base_{cls.lower()}"] = median3(base(b) for b in group)
        evidence[f"n_{cls.lower()}"] = len(group)
        offsets = [base(b) - g for b in group if (g := ctx.ground_z(b)) is not None]
        if len(offsets) < 10:
            continue
        offset = median3(offsets)
        evidence[f"base_minus_ground_{cls.lower()}"] = offset
        # Only Car and Cyclist have enough boxes per lot to judge; the rest stay as evidence.
        normal = NORMAL_BASE_GROUND.get(cls)
        if normal is not None and abs(offset - normal) > BASE_GROUND_TOL:
            flag = True
            evidence[f"ref_{cls.lower()}"] = ref
            evidence[f"normal_base_minus_ground_{cls.lower()}"] = normal
            shifts.append(normal - offset)
    if flag:
        evidence["goi_y_dz"] = round(statistics.median(shifts), 2)
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """L-SIZE: Car size scale vs reference, and the share of each class inside Table 4.3."""
    evidence, flag = {}, False
    cars = [b for b in lot if b["label"] == "Car"]
    if len(cars) >= MIN_BOXES:
        med = [statistics.median(b[k] for b in cars) for k in "lwh"]
        scale = math.prod(m / r for m, r in zip(med, REF_SIZE_CAR)) ** (1 / 3)
        evidence.update({"median_lwh_car": [round(m, 2) for m in med], "scale_car_vs_ref": round(scale, 3)})
        if not SCALE_RANGE[0] <= scale <= SCALE_RANGE[1]:
            flag = True
            evidence["goi_y_scale_car_lwh"] = [round(n / m, 2) for n, m in zip(MODEL_SIZE_CAR, med)]
    for cls, bounds in SIZES.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < MIN_BOXES:
            continue
        inside = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", bounds)) for b in group) / len(group)
        evidence[f"inside_table_{cls.lower()}"] = round(inside, 2)
        if inside < MIN_INSIDE_TABLE:
            flag = True
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def object_offset(box, ctx):
    """Centre of the object's LiDAR points minus the box centre (x, y), or None if too few points.

    Looks 0.5 m beyond the box on each side so a shifted box still catches its object, and drops
    points within 0.3 m of the ground.
    """
    pts = ctx.points_in(dict(box, l=box["l"] + 1.0, w=box["w"] + 1.0, h=box["h"] + 0.6))
    ground = ctx.ground_z(box)
    pts = pts[pts[:, 2] > (ground if ground is not None else base(box)) + 0.3]
    if len(pts) < 10:
        return None
    return float(pts[:, 0].mean()) - box["x"], float(pts[:, 1].mean()) - box["y"]


def fit_shift(boxes, ctx):
    """Least-squares fit offset = (sx, sy) + k * (unit vector towards the sensor).

    LiDAR only sees the near side of an object, so its points sit closer to the sensor than the
    box centre; the k term soaks that up and (sx, sy) is the shift shared by the whole lot.
    """
    rows, target = [], []
    for b in boxes:
        off = object_offset(b, ctx)
        r = math.hypot(b["x"], b["y"])
        if off is None or r < 1.0:
            continue
        rows += [[1.0, 0.0, -b["x"] / r], [0.0, 1.0, -b["y"] / r]]
        target += list(off)
    if len(rows) < 2 * MIN_BOXES:
        return None
    sx, sy, _ = np.linalg.lstsq(np.array(rows), np.array(target), rcond=None)[0]
    return float(sx), float(sy), len(rows) // 2


def batch_rule_xy(lot, ctx):
    """L-XY: planar shift shared by Car and Cyclist boxes, measured against their LiDAR points."""
    evidence = {}
    fit = fit_shift([b for b in lot if b["label"] in ("Car", "Cyclist")], ctx)
    if fit is None:
        return {"flag": False, "type": "L-NONE", "evidence": evidence}
    sx, sy, n = fit
    evidence.update({"shift_xy_m": [round(sx, 2), round(sy, 2)], "shift_m": round(math.hypot(sx, sy), 2),
                     "n_fit": n})
    for cls in ("Car", "Cyclist"):
        part = fit_shift([b for b in lot if b["label"] == cls], ctx)
        if part:
            evidence[f"shift_xy_{cls.lower()}"] = [round(part[0], 2), round(part[1], 2)]
    flag = math.hypot(sx, sy) > XY_TOL
    if flag:
        evidence["goi_y_dx_dy"] = [round(sx, 2), round(sy, 2)]
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def lane_share(boxes):
    """Share of boxes running along x (|cos yaw| > 0.8, |y| > 2 m) with y * cos(yaw) > 0.

    Traffic on one side of the road goes one way, so this share is stable for a model; a class
    whose yaw was turned by pi moves it to 1 - share.
    """
    along = [b for b in boxes if abs(math.cos(b["yaw"])) > 0.8 and abs(b["y"]) > 2]
    if not along:
        return None, 0
    return sum(b["y"] * math.cos(b["yaw"]) > 0 for b in along) / len(along), len(along)


def batch_rule_yaw(lot, ctx):
    """L-YAW: Cyclists reversed against nearby parallel Cars, and each class against lane direction.

    A reversed heading is only a sign: confirm on at least 2 camera views before fixing.
    """
    evidence, flag, classes = {}, False, []
    pairs = flips = 0
    for b in lot:
        if b["label"] != "Cyclist":
            continue
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"
                and min(yaw_diff(o["yaw"], b["yaw"]), math.pi - yaw_diff(o["yaw"], b["yaw"])) < math.radians(30)]
        if not cars:
            continue
        car = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        pairs += 1
        flips += yaw_diff(b["yaw"], car["yaw"]) > math.radians(135)
    if pairs:
        evidence.update({"cyclist_reversed_vs_car": round(flips / pairs, 2), "n_pairs": pairs})
    if pairs >= 8 and flips / pairs > CYC_FLIP_MAX:
        flag = True
        classes.append("Cyclist")
    for cls, limit in LANE_MAX.items():
        share, n = lane_share([b for b in lot if b["label"] == cls])
        if share is None:
            continue
        evidence[f"lane_share_{cls.lower()}"] = round(share, 2)
        evidence[f"n_lane_{cls.lower()}"] = n
        if n >= (15 if cls == "Cyclist" else 30) and share > limit:
            flag = True
            if cls not in classes:
                classes.append(cls)
    if flag:
        evidence["lop_nghi_nguoc"] = classes
        evidence["goi_y_dyaw"] = round(math.pi, 4)
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries, measured = [], {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            measured.update(result.get("evidence", {}))
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        # An unflagged lot keeps every measurement, so the report can compare it with the flagged ones.
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": measured}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
