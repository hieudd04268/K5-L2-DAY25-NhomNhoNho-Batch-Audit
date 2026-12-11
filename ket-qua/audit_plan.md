# Kế hoạch kiểm định · Nhóm NhomNhoNho

Số liệu trước khi xem box (đếm từ `data/lo<n>/prelabel.json`, mỗi lô 6 frame):

| Lô | Tổng box | Car | Cyclist | Pedestrian | Truck | Bus |
|---|---:|---:|---:|---:|---:|---:|
| lo1 | 220 | 142 | 69 | 9 | 0 | 0 |
| lo2 | 145 | 82 | 34 | 14 | 11 | 4 |
| lo3 | 183 | 138 | 38 | 7 | 0 | 0 |
| lo4 | 170 | 135 | 30 | 5 | 0 | 0 |
| lo5 | 182 | 123 | 49 | 10 | 0 | 0 |
| lo6 | 192 | 128 | 59 | 5 | 0 | 0 |

Car (≥ 82 box/lô) và Cyclist (≥ 30 box/lô) đủ box để đo cả lô. Pedestrian, Truck và Bus quá ít (≤ 14) nên chỉ ghi lỗi lẻ, không kết luận lỗi cả lô trên các class này.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- H1 (L-Z): Có ít nhất một lô mà box Car bị nâng hoặc hạ đồng loạt, vì lỗi cả lô thường gặp là sai độ cao. Bác bỏ nếu ở mọi lô, trung vị đáy Car (z − h/2) nằm trong −1,74 ± 0,15 m, đồng thời lệch so với `ctx.ground_z` dưới 0,15 m.
- H2 (L-SIZE): Có ít nhất một lô mà kích thước Car bị co hoặc giãn theo cùng một hệ số. Bác bỏ nếu ở mọi lô, trung vị dài/rộng/cao của Car lệch dưới 8 % so với 4,42 × 1,80 × 1,55 m và ≥ 85 % box Car nằm trong Bảng 4.3.
- H3 (L-YAW): Có ít nhất một lô mà Cyclist (hoặc Car) bị quay ngược. Bác bỏ nếu ở mọi lô, tỉ lệ Cyclist lệch yaw > 135° so với Car gần nhất trong 8 m không vượt quá 2 lần trung vị của 6 lô, và dưới 30 %.
- H4 (L-XY): Có ít nhất một lô mà tâm box lệch đều theo x/y. Bác bỏ nếu ở mọi lô, trung vị độ lệch (tâm box − tâm điểm LiDAR trong box) theo x và theo y đều dưới 0,2 m.
- H0: Lô nào không vượt ngưỡng ở H1–H4 thì coi là L-NONE. Lỗi lẻ (box ma, thiếu box) chỉ ghi vào phiếu lỗi.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (z − h/2) | Car, Cyclist | Đáy tham chiếu README (Car −1,74, Cyclist −1,56) và 5 lô còn lại | Lệch > 0,15 m so với tham chiếu **và** > 0,1 m so với trung vị các lô khác |
| Trung vị (đáy box − `ctx.ground_z`) | Car, Cyclist | 0 m | \|lệch\| > 0,15 m |
| Trung vị dài, rộng, cao | Car, Cyclist | Car 4,42 × 1,80 × 1,55; trung vị các lô khác | Lệch > 8 % ở ít nhất một cạnh |
| Tỉ lệ box nằm trong Bảng 4.3 | Car, Cyclist | Các lô khác | < 85 %, hoặc thấp hơn trung vị 6 lô hơn 15 điểm % |
| Trung vị lệch tâm box − tâm điểm (x, y) | Car | 0 m | > 0,2 m theo x hoặc y |
| Tỉ lệ Cyclist ngược hướng (yaw > 135° so với Car gần nhất ≤ 8 m) | Cyclist | Trung vị 6 lô | > 2 × trung vị **và** > 30 % |
| Tỉ lệ box bị cảnh báo theo mã E | Tất cả | Các lô khác | Gấp > 2 lần trung vị 6 lô |

Chỉ cảnh báo lỗi cả lô khi class có ≥ 20 box trong lô.

## 3. Ngân sách 40 lần mở box

| Lô | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 4 | 2 | 1 | 7 |
| lo2 | 0 | 4 | 2 | 1 | 7 |
| lo3 | 0 | 4 | 2 | 1 | 7 |
| lo4 | 0 | 4 | 2 | 1 | 7 |
| lo5 | 0 | 4 | 2 | 0 | 6 |
| lo6 | 0 | 4 | 2 | 0 | 6 |
| **Cộng** | 0 | 24 | 12 | 4 | **40** |

T1 làm trên frame Day 24, không mở box của 6 lô hôm nay, nên cột T1 bằng 0. 4 lượt dự phòng dùng chung: lô nào cần xác nhận thêm thì lấy, và ghi dòng "thay đổi".

Cách rút box:
- Vòng 2, lô có cảnh báo: mở 3 box bị cảnh báo nặng nhất của class đó, cộng 1 box ngẫu nhiên.
- Vòng 2, lô không có cảnh báo: mở 4 box ngẫu nhiên.
- Vòng 3: mở 2 box khác chưa mở ở vòng 2 để xác minh sau khi sửa.
- Box ngẫu nhiên rút bằng `random.seed("NhomNhoNho")`. Ưu tiên box trong bán kính 50 m và chọn ở các frame khác nhau.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một lô: mở tối đa 3 box của class bị cảnh báo, xem góc nhìn bên và ảnh camera trước khi sửa cả lô. Với L-YAW phải xem camera ít nhất 2 box.
- **Kết luận lỗi cả lô** khi đủ cả hai điều kiện:
  1. Chỉ số của class đó vượt ngưỡng ở mục 2 và lệch rõ so với trung vị các lô khác.
  2. Ít nhất 2/3 box mở ra có cùng lỗi, cùng chiều.

  Tham số sửa lấy từ số đo của script (ví dụ dz = −độ lệch trung vị đáy), không lấy từ một box.
- **Coi lô không có lỗi cả lô** khi không chỉ số nào vượt ngưỡng. Vẫn mở 4 box ngẫu nhiên để tránh bỏ sót. Nếu ≥ 2/4 box có cùng một lỗi thì quay lại đo tiếp bằng script.
- **Sau khi sửa:** chạy lại script (`batch_report_sau_sua.json`). Chỉ số phải về trong ngưỡng, và 2 box xác minh ở vòng 3 phải đúng. Nếu chỉ số xấu đi thì hoàn tác.
- Bằng chứng chỉ có từ 1–2 box hoặc mơ hồ thì chọn **Hold**, ghi `root_cause`.
- Dừng mở box khi lô đã dùng hết phần ngân sách của mình. Muốn dùng dự phòng thì P1 duyệt và ghi dòng "thay đổi".

## 5. Thay đổi sau khóa (ghi giờ và lý do)

-
