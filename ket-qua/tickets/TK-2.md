# TK-2 · lo4: box Car bị thu nhỏ còn khoảng 0,82 lần

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** chinh (đáng kể)
- **Trạng thái:** đã sửa cả lô (`lo4_fixed.json`), chờ P4 xác minh vòng 3
- **Kiểu:** L-SIZE (từng box là E3)
- **Hiện tượng:** Trung vị Car 3,54 × 1,49 × 1,27 m, hệ số 0,816 so với chuẩn 4,42 × 1,80 × 1,55 m. Các lô khác có hệ số 0,94–1,00. **0 %** Car nằm trong Bảng 4.3, lô khác 51–69 %. Cyclist cùng lô bình thường (97 % trong Bảng 4.3).
- **Bằng chứng:**
  - `batch_report.json`: lo4, `batch_rule_size`, scale_car_vs_ref 0.816, inside_table_car 0.0. Bảng class × khoảng cách trong `model_defect_report.md`: 0 % ở cả < 15 m, 15–30 m và 30–50 m, nên không phụ thuộc khoảng cách.
  - `audit_log.csv` dòng 20–22: P3 mở 3 box Car trong CVAT (`s04f27:p3` pp_id 250, `s04f27:p10` pp_id 626, `s03f52:p42` pp_id 526), cả 3/3 đều bị co nhỏ hơn cụm điểm LiDAR (E3).
- **Ví dụ:** s02f27:p9 (pp_id 324, 3,54 × 1,49 × 1,26 m, 376 điểm LiDAR), s03f52:p15 (pp_id 31, 3,55 × 1,55 × 1,28 m), s04f27:p13 (pp_id 447, 3,59 × 1,48 × 1,27 m).
- **Tác động:** 135 box Car, mọi khoảng cách. Box nhỏ hơn xe nên một cạnh lệch > 0,2 m, mỗi box tính là "phải sửa".
- **Đề nghị:** Kiểm tra cấu hình kích thước hoặc anchor của class Car trong bước xuất pre-label lô này. Lỗi chỉ ở Car, không ở Cyclist, nên nhiều khả năng do cấu hình chứ không do cảm biến.
- **Đã làm:** P3 đã áp `--class Car --scale-l 1.16 --scale-w 1.16 --scale-h 1.16 --keep-base` ra `ket-qua/lo4_fixed.json` (135 box Car). Sau sửa: `scale_car_vs_ref` về 0,947, `inside_table_car` lên 53 %, trung vị 4,11 × 1,72 × 1,48 m, đáy giữ +0,092 m. Chờ P4 mở 2 box vòng 3 để xác minh.
