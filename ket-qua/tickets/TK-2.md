# TK-2 · lo4: box Car bị thu nhỏ còn khoảng 0,82 lần

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở, chờ xác nhận bằng mở box ở vòng 2
- **Kiểu:** L-SIZE (từng box là E3)
- **Hiện tượng:** Trung vị Car 3,54 × 1,49 × 1,27 m, hệ số 0,816 so với chuẩn 4,42 × 1,80 × 1,55 m. Các lô khác có hệ số 0,94–1,00. **0 %** Car nằm trong Bảng 4.3, lô khác 51–69 %. Cyclist cùng lô bình thường (97 % trong Bảng 4.3).
- **Bằng chứng:** `batch_report.json`: lo4, `batch_rule_size`, scale_car_vs_ref 0.816, inside_table_car 0.0. Bảng class × khoảng cách trong `model_defect_report.md`: 0 % ở cả < 15 m, 15–30 m và 30–50 m, nên không phụ thuộc khoảng cách.
- **Ví dụ:** s02f27:p9 (pp_id 324, 3,54 × 1,49 × 1,26 m, 376 điểm LiDAR), s03f52:p15 (pp_id 31, 3,55 × 1,55 × 1,28 m), s04f27:p13 (pp_id 447, 3,59 × 1,48 × 1,27 m).
- **Tác động:** 135 box Car, mọi khoảng cách. Box nhỏ hơn xe nên một cạnh lệch > 0,2 m, mỗi box tính là "phải sửa".
- **Đề nghị:** Kiểm tra cấu hình kích thước hoặc anchor của class Car trong bước xuất pre-label lô này. Lỗi chỉ ở Car, không ở Cyclist, nên nhiều khả năng do cấu hình chứ không do cảm biến.
- **Đã làm:** Đã thử trên bản nháp `--class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base`: hệ số về 0,947, 53 % Car trong Bảng 4.3, đáy giữ +0,09 m. Chỉ áp vào `lo4_fixed.json` sau khi mở ≥ 2 box thấy E3.
