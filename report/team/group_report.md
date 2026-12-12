# Báo cáo nhóm · Day 25

- **Mã nhóm:** NhomNhoNho · **Lớp:** L2B · 4 thành viên (P1–P4), phân công trong [TEAM.md](../../TEAM.md)
- **Bằng chứng:** [thư mục `ket-qua/`](../../ket-qua/): [audit_plan](../../ket-qua/audit_plan.md), [batch_report](../../ket-qua/batch_report.json), [batch_report_sau_sua](../../ket-qua/batch_report_sau_sua.json), [audit_log](../../ket-qua/audit_log.csv), [fix_log](../../ket-qua/fix_log.csv), [model_defect_report](../../ket-qua/model_defect_report.md), [tickets](../../ket-qua/tickets/), [qc.csv](../../ket-qua/qc.csv), [decision](../../ket-qua/decision.md), [diagnosis](../../ket-qua/diagnosis.json)

## 1. Bảng 6 batch

| Batch | Chẩn đoán ban đầu (script) | Box đã mở | Phép sửa giữ lại | Sau sửa | QC (`chinh` / `nang` trong mẫu) | Quyết định |
|---|---|---:|---|---|---|---|
| lo1 | `L-XY` lệch ngang (−0,29; +0,28) = 0,40 m, n=192; lô khác 0,04–0,11 m | 0 | Không sửa (chưa đủ 2 box xác nhận) | — | <QC> | **Hold** · cảm biến |
| lo2 | `L-NONE`; đáy Car +0,08 m, hệ số 1,00 | 2 (2/2 OK) | Không cần | — | <QC> | **Release** |
| lo3 | `L-YAW` Cyclist: 8/9 ngược Car song song, chiều làn 0,85 | 4 (3 E1, 1 E6 lẻ) | `dyaw 3,1416` trên 38 Cyclist → `lo3_fixed.json` | ngược 0,11, chiều làn 0,15, hết cảnh báo | <QC> | **Release** · quy trình |
| lo4 | `L-SIZE` Car: hệ số 0,816, 0 % trong Bảng 4.3 | 4 (3 E3, 1 E6 lẻ) | `scale 1,16` giữ đáy trên 135 Car → `lo4_fixed.json` | hệ số 0,947, 53 % trong Bảng 4.3, hết cảnh báo | <QC> | **Release** · quy trình |
| lo5 | `L-NONE`; đáy Car +0,14 m, hệ số 0,956 | 6 (3 E2, 1 E6, 2 OK) | Sửa lẻ từng box: 3 `dz`, xóa 1 box ma → `lo5_fixed.json` | Car n=122, không lỗi cả lô | <QC> | **Release** |
| lo6 | `L-Z` mọi class: đáy Car +0,52 m, Cyclist +0,56 m; lô khác 0,03–0,21 m | 4 (4/4 E2) | `dz −0,44` cả lô (192 box) → `lo6_fixed.json` | đáy Car +0,08, Cyclist +0,12 m, hết cảnh báo | <QC> | **Release** · cảm biến |

Ngân sách: đã dùng 22 trong 40 lượt mở box (20 box khác nhau; lo3 và lo4 mỗi lô mở lại 1 box trên bản đã sửa) theo [audit_plan.md](../../ket-qua/audit_plan.md) (các dòng `opened=Y` trong `audit_log.csv`, chưa tính QC).

## 2. Lỗi của model (không làm lô hỏng)

Chi tiết ở [model_defect_report.md](../../ket-qua/model_defect_report.md) và [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md):
- Model vẽ box Car lên chính xe thu dữ liệu: 30 box ở 5/6 lô (TK-3).
- Cyclist ở gần bị vẽ lơ lửng (đáy +0,40–0,53 m) ở lo1, lo4, lo5.
- Box ma E6 lẻ ở lo3 (`s03f14:p1`), lo4 (`s02f27:p4`), lo5 (`s04f13:p28`, đã xóa).

## 3. Kết luận sau phản biện và điều nhóm bỏ sót

- <Điền sau T7–T8: nhóm giữ hay đổi quyết định nào, số liệu nào thuyết phục; nếu đổi thì ghi vào `ket-qua/verdict_revised.json`.>
- Điều nhóm bỏ sót:
  - lo1 không được mở box nào trong CVAT ở vòng 2, nên lỗi `L-XY` chưa được xác nhận và chưa sửa. Vì vậy lô phải giữ Hold.
  - Hai box ma lẻ ở lo3 và lo4 mới được ghi lại, chưa xóa khỏi tệp đã sửa.
