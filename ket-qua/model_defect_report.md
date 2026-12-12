# Báo cáo lỗi model · Nhóm NhomNhoNho

Số liệu tính trên pre-label gốc `data/lo<n>/prelabel.json`, chỉ xét box trong bán kính 50 m, bằng `src/batch_checks.py` (`batch_report.json`, `flags.csv`) và nhật ký `audit_log.csv`. Mã vai thay cho tên người.

## 1. Tóm tắt

- **Bốn lô có lỗi cả lô, mỗi lô một kiểu** (cảnh báo của script, so với 5 lô còn lại):
  - lo6 · `L-Z`: mọi class cao hơn mặt đất +0,52 m.
  - lo4 · `L-SIZE`: Car bị thu nhỏ về hệ số 0,82.
  - lo1 · `L-XY`: cả lô lệch ngang 0,40 m.
  - lo3 · `L-YAW`: Cyclist bị quay ngược.
- **lo6, lo3, lo4 đã xác nhận và sửa:**
  - lo6: P1 mở 4 box, cả 4 cao hơn vật thể (E2). Hạ cả lô `dz −0,44 m` (`lo6_fixed.json`) thì đáy Car về +0,08 m và script hết cảnh báo.
  - lo3: P3 mở 3 Cyclist trên CVAT và camera (`s05f12:p4`, `s03f45:p2`, `s03f45:p34`), cả 3 đều ngược 180° (E1); xoay Cyclist `dyaw +3,1416` (`lo3_fixed.json`) đưa `cyclist_reversed_vs_car` từ 0,89 về 0,11 và `lane_share_cyclist` từ 0,85 về 0,15. Ngoài ra 1 box ngẫu nhiên (`s03f14:p1`, Car) là box ma E6 gắn nhầm hàng cây/rào chắn (lỗi lẻ, chưa xóa).
  - lo4: P3 mở 3 Car trên CVAT (`s04f27:p3`, `s04f27:p10`, `s03f52:p42`), cả 3 đều co nhỏ hơn cụm điểm LiDAR (E3); phóng to Car `scale 1,16 + keep-base` (`lo4_fixed.json`) đưa `scale_car_vs_ref` từ 0,816 về 0,947 và `inside_table_car` từ 0 % lên 53 %. Ngoài ra 1 box ngẫu nhiên (`s02f27:p4`, Pedestrian) là box ma E6 gắn nhầm bụi cây (lỗi lẻ, chưa xóa).
  - lo1 đang chờ P2 mở box và sửa ở vòng 2.
- **lo2 và lo5 không có lỗi cả lô theo các chỉ số tổng hợp**, nhưng kiểm tra mẫu vòng 2–4 xác nhận lỗi lẻ tại lo5 và đã sửa: 3 box Car lệch đáy (E2) được chỉnh riêng từng box, 1 box ma Car (E6) bị xóa; xem [TK-4](tickets/TK-4.md). Các lỗi này không cho thấy độ lệch chung cần sửa toàn lô.
- **Ngoài lỗi cả lô, model có hai điểm yếu lặp trên nhiều lô** (lỗi của model, không làm lô hỏng):
  - vẽ một box Car lên chính xe thu dữ liệu: 30 box ở 5/6 lô;
  - Cyclist ở gần bị vẽ lơ lửng: đáy +0,40–0,53 m ở lo1, lo4, lo5.

## 2. Lỗi theo class × khoảng cách × lô

Mỗi ô ghi: số box · tỉ lệ box bị cờ E2 (đáy lệch mặt đất > 0,3 m) · trung vị (đáy − mặt đất LiDAR) · tỉ lệ box nằm trong Bảng 4.3.

| Lô | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---|---|---|---|
| lo1 | Car | 29 · 31 % · +0,13 · 59 % | 55 · 33 % · +0,07 · 56 % | 57 · 40 % · −0,02 · 58 % | flags.csv, batch_checks |
| lo1 | Cyclist | 9 · 78 % · **+0,49** · 100 % | 35 · 60 % · **+0,43** · 89 % | 25 · 28 % · +0,01 · 96 % | ″ |
| lo2 | Car | 17 · 6 % · +0,10 · 29 % | 17 · 18 % · +0,10 · 35 % | 27 · 11 % · +0,04 · 74 % | ″ |
| lo2 | Cyclist | 3 · 0 % · +0,19 · 100 % | 16 · 25 % · +0,09 · 50 % | 11 · 9 % · +0,08 · 45 % | ″ |
| lo3 | Car | 31 · 10 % · +0,06 · 52 % | 43 · 12 % · +0,08 · 53 % | 64 · 34 % · −0,02 · 70 % | ″ |
| lo3 | Cyclist | 9 · 44 % · +0,06 · 100 % | 15 · 33 % · +0,11 · 100 % | 14 · 43 % · −0,02 · 93 % | ″ |
| lo4 | Car | 28 · 36 % · +0,12 · **0 %** | 51 · 27 % · +0,06 · **0 %** | 56 · 21 % · +0,09 · **0 %** | ″ |
| lo4 | Cyclist | 4 · 75 % · **+0,50** · 100 % | 16 · 62 % · **+0,40** · 100 % | 10 · 10 % · −0,05 · 90 % | ″ |
| lo5 | Car | 29 · 28 % · +0,15 · 66 % | 36 · 36 % · +0,15 · 61 % | 58 · 26 % · +0,11 · 76 % | ″ |
| lo5 | Cyclist | 4 · 75 % · **+0,53** · 100 % | 24 · 38 % · +0,04 · 96 % | 21 · 29 % · −0,19 · 90 % | ″ |
| lo6 | Car | 32 · **91 %** · **+0,59** · 47 % | 51 · **63 %** · **+0,43** · 57 % | 45 · **67 %** · **+0,50** · 53 % | ″ |
| lo6 | Cyclist | 9 · **100 %** · **+0,85** · 100 % | 31 · **81 %** · **+0,80** · 94 % | 19 · 32 % · +0,23 · 100 % | ″ |

Pedestrian (5–14 box/lô), Truck (8, chỉ lo2) và Bus (2, chỉ lo2) quá ít để chia khoảng cách, nên chỉ ghi lỗi lẻ.

Đọc bảng:
- lo6 cao ở **mọi** khoảng cách và mọi class, nên đó là lỗi cả lô.
- lo4 có 0 % Car trong Bảng 4.3 ở mọi khoảng cách, nên đó là lỗi cả lô.
- Cyclist ở dưới 30 m lơ lửng +0,40–0,53 m ở **ba lô khác nhau** (lo1, lo4, lo5), trong khi Car cùng lô bình thường. Đây là điểm yếu của model với Cyclist ở gần, không phải lỗi của riêng lô nào.
- Riêng lo5, trung vị Cyclist toàn lô chỉ +0,03 m; tuy nhiên 4 Cyclist dưới 15 m có 75 % bị cờ E2. Vì vậy cần tiếp tục rà box Cyclist gần theo mẫu, không áp dụng dịch đáy cho cả lô.

**Lỗi lặp trên nhiều lô:**

| Hiện tượng | lo1 | lo2 | lo3 | lo4 | lo5 | lo6 | Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|
| Box Car trên chính xe mình (tâm cách LiDAR < 2,5 m) | 6 | 0 | 7 | 5 | 5 | 7 | **30** |
| Box có < 5 điểm LiDAR (nghi E6) | 18/219 | 1/114 | 4/183 | 9/170 | 10/182 | 8/192 | 50 |

## 3. Nguyên nhân gốc

| Lô | Nguyên nhân | Bằng chứng |
|---|---|---|
| lo6 · L-Z | cảm biến | Mọi class cao lên gần như cùng một khoảng (Car +0,52, Cyclist +0,56, Pedestrian đáy −0,85 m so với −1,14 đến −1,73 m ở lô khác), ở mọi khoảng cách. Một độ lệch cố định cho cả lô giống sai calib chiều cao LiDAR. Model không tự sinh lỗi chỉ trên một lô: 5 lô cùng model chỉ lệch 0,03–0,21 m. |
| lo1 · L-XY | cảm biến | Car (−0,27; +0,24) và Cyclist (−0,16; +0,33) lệch cùng chiều và cùng độ lớn. Một phép dịch chung cho cả lô giống sai calib vị trí LiDAR. Các lô khác lệch 0,04–0,11 m. |
| lo4 · L-SIZE | quy trình | Chỉ Car bị co (3,54 × 1,49 × 1,27 m, hệ số 0,82), Cyclist bình thường (97 % trong Bảng 4.3). Lỗi gắn với một class giống sai cấu hình kích thước hoặc anchor khi xuất pre-label. |
| lo3 · L-YAW | quy trình | Chỉ Cyclist quay ngược (8/9 ngược Car bên cạnh), Car bình thường (lane_share 0,38, giống lô khác). Lỗi gắn với một class giống sai quy ước hướng khi chuyển định dạng. P3 đã xác nhận bằng camera trên 3/3 Cyclist (`s05f12:p4`, `s03f45:p2`, `s03f45:p34`) đều ngược 180°. |
| Mọi lô · box trên xe mình | model | 30 box ở 5/6 lô, cùng kiểu với Day 24 (18/18 frame). Model không lọc điểm của chính xe. |
| lo1, lo4, lo5 · Cyclist gần lơ lửng | model | +0,40–0,53 m ở dưới 30 m trên ba lô, nên không phải lỗi của một lô. |
| lo5 · lỗi lẻ đã xác nhận | quy trình gán / đầu ra model | P4 xác nhận 3 Car lệch đáy E2 (s01f40:p9, s02f33:p10, s02f33:p12) và một box ma E6 (s04f13:p28); đã chỉnh hoặc xóa từng box, không sửa cả lô. Chi tiết tại TK-4 và `fix_log.csv`. |

## 4. So với Day 24

Tham chiếu Day 24 của nhóm (`gold_report.md`, `decision.md`, `script_report.md`):

1. **Sai đáy (E2) vẫn là lỗi chính.**
   - Day 24: E2 chiếm 30/46 dòng nhật ký vòng 1 (65 %), và cả 6/60 lỗi QC5 là E2. Nhóm Rework vì lỗi chính chiếm 10 %.
   - Hôm nay: E2 lại là cờ nhiều nhất ở mọi lô (13–41 % box, lo6 70 %).
   - Khác biệt: ở Day 24 E2 là lỗi lẻ do người gán. Ở lo6, E2 là **lỗi cả lô**: mọi box lệch cùng chiều và cùng khoảng, nên một phép `dz` sửa được cả lô thay vì sửa từng box.
2. **PointPillars đặt box Car lên chính xe mình.** Day 24 thấy lỗi này ở 18/18 frame, và còn 3 box lọt vào bản v1. Hôm nay vẫn còn: 30 box ở 5/6 lô. Lô duy nhất không có là lo2. lo2 cũng khác ở chỗ không có `pp_score` và ít box hơn, nên có thể lo2 đến từ nguồn khác.
3. **Ngược đầu (E1).** Day 24, luật `R_AXIS` chỉ đo trục, không phân biệt quay 180°, nên 0/8 cờ khớp. Hôm nay nhóm đo hướng bằng cách so với Car song song bên cạnh và chiều làn, nhờ đó bắt được lo3. Hướng của Car khi cả lô cùng quay vẫn chưa đo được (xem mục 5).

## 5. Chưa xem

- **lo1 chưa mở box** khi viết bản này, mới có bằng chứng script (lo3, lo4, lo6 đã mở ở vòng 2 và đang chờ xác minh vòng 3).
- **Cyclist gần ở lo5:** chỉ số theo khoảng cách cảnh báo đáy trung vị +0,53 m ở 4 box dưới 15 m; nhật ký P4 hiện chưa mở trực tiếp box Cyclist nào để xác nhận/sửa điểm yếu này. Không suy rộng thành lỗi toàn lô vì trung vị Cyclist cả lô là +0,03 m.
- **30 box trên xe mình** mới đếm bằng script (tâm < 2,5 m), chưa mở box nào để xác nhận, nên chưa xóa khỏi tệp sửa.
- **Hướng của Car khi cả lô cùng quay π:** script không đo được, vì Car so với Car lân cận không thấy khác.
- **Pedestrian, Truck, Bus:** quá ít box để đánh giá theo lô.
- **Thiếu box (E5) và sai class (E4):** script không đo. Chỉ QC ở T6 mới thấy.
- **lo2:** vì sao ít box và không có `pp_score` thì chưa rõ.
