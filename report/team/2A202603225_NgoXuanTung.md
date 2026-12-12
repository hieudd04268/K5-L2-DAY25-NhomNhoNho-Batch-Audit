# Báo cáo cá nhân · Day 25

- **Họ và tên:** Ngô Xuân Tùng
- **MSSV:** 2A202603225
- **Mã vai:** P3
- **Nhóm:** NhomNhoNho · **Lớp:** L2B
- **Máy phụ trách:** `lo3`, `lo4`

## 1. Phần việc P3 đã thực hiện

- **T4 · Vòng 1 (`lo5`):** Đọc báo cáo script (`ket-qua/batch_report.json`), xác định `lo5` không có lỗi cả lô (`L-NONE`).
- **T4 · Vòng 2 (`lo3`, `lo4`):**
  - Mở 8 box trên CVAT và ghi vào `ket-qua/audit_log.csv` (dòng 14–17, 20–23): xác nhận `lo3` bị `L-YAW` (3/3 Cyclist `s05f12:p4`, `s03f45:p2`, `s03f45:p34` ngược 180° trên camera) và `lo4` bị `L-SIZE` (3/3 Car `s04f27:p3`, `s04f27:p10`, `s03f52:p42` co nhỏ hơn cụm điểm LiDAR); phát hiện thêm 2 box ma `E6` lẻ (`lo3:s03f14:p1`, `lo4:s02f27:p4`).
  - Sửa cả lô bằng `scripts/fix_lot.py` ra `ket-qua/lo3_fixed.json` (`dyaw +3.1416`, 38 Cyclist) và `ket-qua/lo4_fixed.json` (`scale-l/w/h 1.16 + keep-base`, 135 Car), ghi `ket-qua/fix_log.csv`, chạy lại `ket-qua/batch_report_sau_sua.json`, và đẩy 2 bản đã sửa lên CVAT (`task 53`, `task 54`) kiểm tra trực quan đạt.
- **T4 · Vòng 3 (`lo2`, `lo1`):**
  - Đã xác minh `lo2` trên CVAT: mở 2 box `s04f12:p19` (Car) và `s01f44:p31` (Cyclist), cả 2 đạt `OK` (`ket-qua/audit_log.csv` dòng 12–13).
  - `lo1` (`s04f15:p22`, `s03f49:p26`): chờ P2 hoàn tất `lo1_fixed.json` để xác minh sau sửa.
- **T5 · Báo cáo lỗi model & phiếu lỗi:** Đồng bộ `ket-qua/model_defect_report.md` và `ket-qua/tickets/TK-2.md` với bằng chứng CVAT và kết quả sửa `lo3`, `lo4`; theo dõi ngân sách soi trong `ket-qua/audit_log.csv` (16/40 lượt tính đến hiện tại).
- **T6 · QC (`lo3`, `lo4`):** Đã chấm đủ 18 box trên bản đã sửa (`task 53`, `task 54`) vào `ket-qua/qc.csv`: `lo3` đạt 2/8 OK, 6/8 `E6` (`nang`, gồm 5 box ma hàng cây/mặt đường và 1 box trên xe ego `TK-3`; `qc_sample.py` gợi ý `Rework` do E6 lặp 6/8, không còn lỗi `E1` ngược hướng); `lo4` đạt 5/10 OK, 1 `E3` nhẹ, 1 `E4` chính, 1 `E2` chính, 2 `E6` nặng (`qc_sample.py` gợi ý `Release`).

## 2. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm 33 % công (8,7 so với 13 công vẽ mới trên `s01f18`), nhưng tốn nhiều công xóa box ma | 19 box ma cần xóa (5,7/8,7 công); Car gần 0–30 m đáng tin (7/11 khớp), Cyclist không đáng tin (0/8 khớp) | Lọc bớt box ma và box trùng thân xe trước khi giao nhãn |
| Lô của tôi ở vòng 1 (`lo5`) | Không có lỗi cả lô (`L-NONE`) | Đáy Car +0,14 m, Cyclist +0,03 m, hệ số Car 0,956, dịch ngang 0,11 m, Cyclist ngược 0,31 đều bình thường | Chuyển P4 mở kiểm tra vòng 2; theo dõi lỗi lẻ Cyclist gần lơ lửng |
| Lô của tôi ở vòng 2 (`lo3`, `lo4`) | `lo3` bị `L-YAW` (Cyclist ngược 180°); `lo4` bị `L-SIZE` (Car thu nhỏ 0,816×) | `lo3`: 3/3 Cyclist mở trên camera ngược 180°; `lo4`: 3/3 Car nhỏ hơn cụm điểm LiDAR, 0 % trong Bảng 4.3 | Đã xuất `lo3_fixed.json`, `lo4_fixed.json` và kiểm trực quan trên CVAT; chờ P4 xác minh vòng 3 |
| Lô của tôi ở vòng 3 (`lo2`, `lo1`) | `lo2` đạt `OK` (2/2 box xác minh); `lo1` chờ bản sửa của P2 | `lo2`: `s04f12:p19` ôm hết xe (lệch yaw nhẹ dưới ngưỡng E1), `s01f44:p31` ôm gọn cụm điểm, đáy −0,03 m | Đợi P2 push `lo1_fixed.json` để mở xác minh `s04f15:p22` và `s03f49:p26` |
| Một cảnh báo của script mà tôi cho là nhầm | Pedestrian `lo5` có đáy +0,49 m không phải lỗi cả lô | Chỉ có 10 box, lệch cả hai chiều (lỗi lẻ), trong khi Car (+0,14 m) và Cyclist (+0,03 m) cùng lô bình thường | Không chạy phép sửa cả lô cho `lo5`, chỉ ghi nhận ở mục lỗi lẻ / báo cáo lỗi model |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo3:s03f14:p1` (Car) và `lo4:s02f27:p4` (Pedestrian) là box ma `E6` | Rút ngẫu nhiên kiểm tra, mở CVAT + camera thấy không có vật thật (gắn nhầm hàng cây/rào chắn và bụi cây) | Ghi mã `E6` (`scope=le`) vào `audit_log.csv` và cảnh báo cho đội model |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu (điền sau T7):**
- `[Cập nhật sau khi Coach công bố đáp án ở T7]`

## 3. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box chỉ xảy ra rải rác, không cùng chiều/độ lớn nên phải sửa từng box; còn lỗi cả lô lặp đồng loạt trên cả một class hoặc toàn bộ lô với cùng chiều và độ lớn, nên sửa được bằng một phép biến đổi chung (`fix_lot.py`).
   - Ví dụ **`L-SIZE` ở `lo4`** (`ket-qua/batch_report.json`): toàn bộ 135 box Car bị thu nhỏ về trung vị `3,54 × 1,49 × 1,27 m` (`scale_car_vs_ref = 0,816`), **`0 %`** nằm trong Bảng 4.3 ở cả 3 dải khoảng cách (`< 15 m`, `15–30 m`, `30–50 m`), trong khi 5 lô còn lại đạt `0,94–1,00` và `51–69 %` trong Bảng 4.3 (và Cyclist cùng `lo4` bình thường với `97 %`).

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Chỉ giữ bản sửa trong `ket-qua/` khi **cả hai điều kiện đều đạt**: (1) chạy lại `batch_checks.py` thấy chỉ số lỗi về ngưỡng bình thường mà không làm xấu các chỉ số khác, và (2) mở trực tiếp ít nhất **2 box khác** (chưa mở ở vòng 2) trên CVAT ở vòng 3 để xác nhận vật lý khớp điểm LiDAR/camera. Nếu chỉ số xấu đi hoặc mở box thấy lệch nặng hơn thì hoàn tác và bỏ bản thử khỏi `ket-qua/`.
   - Ví dụ **`lo4`** sau `--class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base`: `scale_car_vs_ref` tăng từ **`0,816` → `0,947`**, `inside_table_car` từ **`0 %` → `53 %`**, trung vị về `4,11 × 1,72 × 1,48 m` và đáy vẫn giữ sát mặt đất (`+0,092 m`). Xác minh trên 2 box khác ở vòng 3 (`s04f07:p9`, `s02f06:p5` do P4 mở) và kiểm trực quan `s04f27:p3` (`pp_id=250`) trên CVAT thấy box ôm sát cụm điểm LiDAR.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Lô có dưới 8 box trong bán kính 50 m thì xem hết 7 box đó (lệnh `qc_sample.py` tự bù thêm từ lô khác cho đủ 60), chọn quyết định **`Hold`** và giữ nguyên `Hold` đến lúc nộp.
   - Ghi rõ lý do thiếu mẫu vào trường **`"qc_shortfall"`** của lô đó trong **`ket-qua/diagnosis.json`** (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) và nêu rõ trong `ket-qua/decision.md`.
