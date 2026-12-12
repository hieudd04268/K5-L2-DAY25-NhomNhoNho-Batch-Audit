# Báo cáo nhóm · Day 25

- **Mã nhóm:** NhomNhoNho · **Lớp:** L2B · 4 thành viên (P1–P4), phân công trong [TEAM.md](../../TEAM.md)
- **Bằng chứng:** [thư mục `ket-qua/`](../../ket-qua/): [audit_plan](../../ket-qua/audit_plan.md), [batch_report](../../ket-qua/batch_report.json), [batch_report_sau_sua](../../ket-qua/batch_report_sau_sua.json), [audit_log](../../ket-qua/audit_log.csv), [fix_log](../../ket-qua/fix_log.csv), [model_defect_report](../../ket-qua/model_defect_report.md), [tickets](../../ket-qua/tickets/), [qc.csv](../../ket-qua/qc.csv), [decision](../../ket-qua/decision.md), [diagnosis](../../ket-qua/diagnosis.json)

## 1. Bảng 6 batch

| Batch | Chẩn đoán ban đầu (script) | Box đã mở | Phép sửa giữ lại | Sau sửa | QC (`chinh` / `nang` trong mẫu) | Quyết định |
|---|---|---:|---|---|---|---|
| lo1 | `L-XY` lệch ngang (−0,29; +0,28) = 0,40 m, n=192; lô khác 0,04–0,11 m | 2 (v3: 2/2 OK sau sửa) | `dx −0,29, dy +0,28` cả lô (220 box) → `lo1_fixed.json` | lệch còn 0,11 m, hết cảnh báo | 2 `chinh` / 2 `nang` (9 box, E6 2/9) | **Release** · cảm biến |
| lo2 | `L-NONE`; đáy Car +0,08 m, hệ số 1,00 | 2 (2/2 OK) | Không sửa cả lô (`lo2_fixed.json`) | Không lỗi cả lô | 1 `chinh` / 1 `nang` (11 box, E6 1/11) | **Release** |
| lo3 | `L-YAW` Cyclist: 8/9 ngược Car song song, chiều làn 0,85 | 5 (3 E1, 1 E6 lẻ, 1 kiểm chứng OK) | `dyaw 3,1416` trên 38 Cyclist → `lo3_fixed.json` | ngược 0,11, chiều làn 0,15, hết cảnh báo | 0 `chinh` / 6 `nang` (8 box, E6 6/8; hết E1) | **Release** · quy trình |
| lo4 | `L-SIZE` Car: hệ số 0,816, 0 % trong Bảng 4.3 | 5 (3 E3, 1 E6 lẻ, 1 kiểm chứng OK) | `scale 1,16` giữ đáy trên 135 Car → `lo4_fixed.json` | hệ số 0,947, 53 % trong Bảng 4.3, hết cảnh báo | 2 `chinh` / 2 `nang` (10 box, E6 2/10) | **Release** · quy trình |
| lo5 | `L-NONE`; đáy Car +0,14 m, hệ số 0,956 | 6 (3 E2, 1 E6, 2 OK) | Sửa lẻ từng box: 3 `dz`, xóa 1 box ma → `lo5_fixed.json` | Car n=122, không lỗi cả lô | 2 `chinh` / 3 `nang` (11 box, E6 3/11) | **Release** |
| lo6 | `L-Z` mọi class: đáy Car +0,52 m, Cyclist +0,56 m; lô khác 0,03–0,21 m | 4 (4/4 E2) | `dz −0,44` cả lô (192 box) → `lo6_fixed.json` | đáy Car +0,08, Cyclist +0,12 m, hết cảnh báo | 3 `chinh` / 2 `nang` (11 box, E2 3/11) | **Release** · cảm biến |

Ngân sách: đã dùng **24 trong 40 lượt** mở box (dư 16 lượt) theo [audit_plan.md](../../ket-qua/audit_plan.md) (các dòng `opened=Y` trong `audit_log.csv`; 60 box QC ở T6 không tính vào ngân sách).

## 2. Lỗi của model (không làm lô hỏng)

Chi tiết ở [model_defect_report.md](../../ket-qua/model_defect_report.md) và [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md), [TK-4](../../ket-qua/tickets/TK-4.md):
- Model vẽ box Car lên chính xe thu dữ liệu: 30 box ở 5/6 lô (`TK-3`), xuất hiện lại trong QC ở `lo3:s05f24:p14`, `lo5:s04f13:p13`, `lo6:s01f43:p25`.
- Cyclist ở gần bị vẽ lơ lửng (đáy +0,40–0,53 m) ở `lo1`, `lo4`, `lo5`.
- Box ma `E6` gắn vào hàng cây/thân cây/cột đèn/hàng rào và sai class (`lo1:s05f39:p32` là Bus gắn nhầm Car), lặp trên nhiều lô nên được ghi báo cáo lỗi model, không làm lô hỏng.

## 3. Kết luận tự đối chiếu và điều nhóm bỏ sót

- **Quyết định cuối (giữ nguyên bản khóa `lock-d25`, không cần `verdict_revised.json`):** Cả 6/6 lô chọn **Release** trên bộ 6 tệp `_fixed.json` cuối. Sau khi sửa 4 lô bị cài lỗi cả lô (`lo1 L-XY`, `lo3 L-YAW`, `lo4 L-SIZE`, `lo6 L-Z`), `batch_report_sau_sua.json` hết sạch cảnh báo trên cả 6 lô; `qc_sample.py summary` (60/60 box hợp lệ, seed `NhomNhoNho`) gợi ý `Release` cho 5/6 lô (`lo1, lo2, lo4, lo5, lo6`). Riêng `lo3` có 6/8 box QC bị `E6` nặng nhưng đều là lỗi box ma tự nhiên của model lặp đa lô (lỗi `L-YAW` đã sửa sạch, `s05f12:p4` đã xuôi hướng), nên vẫn giữ **Release** theo đúng luật quyết định.
- **Điều nhóm bỏ sót và bài học tự đối chiếu:**
  - Ở T4, nhóm mới chỉ kiểm chứng vòng 3 đầy đủ trên `lo1, lo2, lo5`, còn `lo3, lo4` mới mở lại đúng box vòng 2 (P4 chưa mở 2 box vòng 3 riêng trước T6) và `lo6` chưa mở vòng 3 trên `audit_log.csv` (bù lại đã QC 11 box ở T6).
  - Nếu chỉ nhìn số đo LiDAR ở T6 mà không chiếu lên ảnh camera, dễ phân loại nhầm box ma nhiều điểm (thân cây/hàng rào/cột đèn) thành lỗi đáy `E2` hoặc `OK`, và bỏ sót lỗi sai class (`lo1:s05f39:p32` là Bus). Sau khi đối chiếu ảnh camera cho 8 box nghi vấn, 6/8 box đã được chỉnh lại chính xác mã lỗi.
  - Hai box ma lẻ ở `lo3` (`s03f14:p1`) và `lo4` (`s02f27:p4`) cùng 30 box trên xe ego mới ghi phiếu lỗi (`TK-3`), chưa lọc tự động khỏi tệp sửa.
