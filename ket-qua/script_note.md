# Ghi chú script · Nhóm NhomNhoNho

Lệnh: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv`. Chỉ xét box trong bán kính 50 m. Một lô chỉ bị cảnh báo khi class có đủ box: Car, Cyclist ≥ 20 box (riêng L-Z ≥ 10 box có mặt đất). Pedestrian, Truck, Bus có ≤ 14 box mỗi lô nên chỉ ghi số, không kết luận.

Ngưỡng "bình thường" lấy từ chính model này trên các lô không bị cảnh báo. Mỗi lô được so với các lô còn lại, không chỉ so với số chuẩn trong README, vì model vốn vẽ Car ngắn hơn chuẩn (dài 4,03 m so với 4,42 m) và đáy box cao hơn mặt đất khoảng 0,08 m.

## 1. Quy tắc đo cả lô bắt được gì, với ngưỡng nào

| Quy tắc | Đo gì | Ngưỡng cảnh báo | Lô bị cảnh báo | Số của lô đó | Các lô còn lại | Gợi ý sửa |
|---|---|---|---|---|---|---|
| `batch_rule_base` → L-Z | Trung vị (đáy box − mặt đất LiDAR quanh box), riêng Car và Cyclist | Lệch > 0,25 m so với mức bình thường (Car 0,08, Cyclist 0,12) | **lo6** | Car +0,52 m (n=128), Cyclist +0,56 m (n=59); đáy Car −1,23 m so với chuẩn −1,74 m | Car 0,05–0,14; Cyclist 0,03–0,21 | `--dz -0.44` cho mọi class |
| `batch_rule_size` → L-SIZE | Trung vị dài/rộng/cao của Car so với 4,42 × 1,80 × 1,55 (trung bình nhân ba tỉ lệ); tỉ lệ box nằm trong Bảng 4.3 | Hệ số ngoài 0,87–1,10, hoặc < 30 % box trong Bảng 4.3 | **lo4** | Car 3,54 × 1,49 × 1,27 m, hệ số 0,816; 0 % Car trong Bảng 4.3 | Hệ số 0,94–1,00; Car trong Bảng 4.3 51–69 % | `--class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base` |
| `batch_rule_xy` → L-XY | Độ dịch chung (sx, sy) giữa tâm điểm LiDAR và tâm box của Car + Cyclist, khử lệch do LiDAR chỉ thấy mặt gần | > 0,20 m | **lo1** | (−0,29; +0,28), độ dài 0,40 m (n=192). Car (−0,27; +0,24) và Cyclist (−0,16; +0,33) cùng chiều | 0,04–0,11 m | `--dx -0.29 --dy 0.28` |
| `batch_rule_yaw` → L-YAW | (a) tỉ lệ Cyclist ngược > 135° so với Car song song gần nhất trong 8 m; (b) tỉ lệ box đi theo chiều làn (y·cos yaw > 0) | (a) > 0,70 với ≥ 8 cặp; (b) Cyclist > 0,75 (≥ 15 box), Car > 0,60 (≥ 30 box) | **lo3** (Cyclist) | (a) 8/9 = 0,89; (b) 17/20 = 0,85 | (a) 0,00–0,50; (b) 0,08–0,51 | `--class Cyclist --dyaw 3.1416` |

lo2 và lo5 không vượt ngưỡng nào: L-NONE.

**Kiểm lại phép sửa:** áp 4 phép sửa trên vào bản thử trong `local/fixtest/` rồi chạy lại script, cả 6 lô về L-NONE.
- lo6: đáy Car còn +0,08 m, Cyclist +0,12 m.
- lo4: hệ số 0,947, Car trong Bảng 4.3 53 %, đáy Car +0,09 m. Không dùng `--keep-base` thì đáy tụt xuống −0,01 m, nên chọn `--keep-base`.
- lo1: độ dịch còn 0,11 m.
- lo3: Cyclist ngược còn 0,11.

Chỉ đưa tệp vào `ket-qua/` sau khi mở box xác nhận ở T4.

## 2. Cảnh báo nhầm đã thấy (lô nào, vì sao)

- **lo5 · Pedestrian (đã loại khỏi luật).** Bản đầu xét mọi class nên cảnh báo L-Z ở lo5, vì đáy Pedestrian cao hơn mặt đất 0,49 m. Lô này chỉ có 10 Pedestrian và độ lệch không cùng chiều: box p21 ở s01f18 cao hơn mặt đất 0,74 m, còn s01f18:p12 thấp hơn 0,45 m. Car (+0,14) và Cyclist (+0,03) của lo5 vẫn bình thường. Đây là lỗi lẻ, không phải lỗi cả lô, nên luật L-Z giờ chỉ kết luận trên Car và Cyclist.
- **Luật mẫu so với số chuẩn README (đã thay).** Luật mẫu so trung vị đáy box với `REF_BASE` (ngưỡng 0,25 m) và cảnh báo L-Z ở lo1, lo3, lo4, lo6. Ở lo1 và lo4, đáy Cyclist khoảng −1,15 m so với chuẩn −1,56 m, nhưng tính theo mặt đất quanh box thì chỉ cao 0,21 m, giống các lô khác. Lý do là mặt đường trong cảnh không phẳng ở −1,7 m. Luật mới đo so với mặt đất LiDAR nên không còn cảnh báo nhầm này.
- **Box lẻ (`flags.csv`).** E2 (đáy lệch mặt đất > 0,3 m) xuất hiện ở mọi lô, 13–41 % box, và 70 % ở lo6. Do đó E2 ở một box không đủ để kết luận cả lô. E6 (< 5 điểm LiDAR) bắt cả vật thật ở xa hoặc bị che, nên cần xem camera trước khi xóa.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Hướng của Car khi cả lô bị xoay π.** So Car với Car lân cận không thấy gì vì tất cả cùng xoay. Luật (b) "chiều làn" chỉ là dấu hiệu gián tiếp, vì phụ thuộc cảnh có hai chiều xe hay không. Cách bù: mỗi lô mở 1–2 Car ở gần, xem ảnh camera đầu xe.
- **L-YAW của Cyclist ở lo3 chỉ dựa trên 9 cặp Cyclist–Car.** Phải xem camera ít nhất 2 Cyclist ở lo3 trước khi xoay cả class (theo kế hoạch, mục 4).
- **Pedestrian, Truck, Bus** quá ít box để đo cả lô. Lỗi trên các class này chỉ phát hiện được khi mở box hoặc QC, và ghi vào phiếu lỗi.
- **Lỗi lẻ: box ma (E6), thiếu box (E5), sai class (E4).** Script không bắt thiếu box và sai class. Cách bù: dùng lượt mở ngẫu nhiên trong kế hoạch, cùng QC 60 box ở T6.
- **lo2 khác các lô còn lại:**
  - ít box hơn: 19 box/frame, các lô khác 28–36;
  - không có `pp_score`;
  - kích thước Car gần số chuẩn: hệ số 1,00, các lô khác khoảng 0,95.

  Không luật nào vượt ngưỡng, nên script ghi L-NONE. Cần mở 4 box ngẫu nhiên như kế hoạch để chắc lô này không có kiểu lỗi khác (L-OTHER), ví dụ thiếu box hàng loạt.
- **Độ dịch L-XY đo bằng tâm điểm LiDAR** nên nhiễu với vật ở xa, ít điểm. Sau khi sửa lo1 vẫn còn 0,11 m, ngang mức các lô khác. Cần mở 2–3 box Car ở gần để xác nhận chiều dịch trước khi sửa.

## Dùng AI

P1 dùng Claude để gợi ý các luật đo cả lô và ngưỡng, và soạn nháp ghi chú này. Chỉ đưa số liệu nhãn (tọa độ, kích thước, số điểm LiDAR đếm được), không đưa ảnh camera hay dữ liệu VF.

Cách nhóm kiểm lại các luật AI gợi ý:
1. Chạy script trên cả 6 lô. So từng chỉ số của mỗi lô với 5 lô còn lại, không chỉ với số chuẩn README.
2. Chạy test của repo (`python -m unittest tests.test_tools`) để chắc luật mới không cảnh báo nhầm trên 5 lô sạch của dữ liệu giả.
3. Áp phép sửa trên bản nháp trong `local/`, chạy lại script để chắc cảnh báo hết mà chỉ số không xấu đi. Từ bước này nhóm chọn `--keep-base` cho lo4.
4. Mở box trong CVAT để xác nhận trước khi sửa thật: lo6 4/4 box E2 (P1). Các lô khác xem `audit_log.csv`.
5. Bỏ cảnh báo L-Z do Pedestrian ở lo5, vì chỉ có 10 box và lệch cả hai chiều.
