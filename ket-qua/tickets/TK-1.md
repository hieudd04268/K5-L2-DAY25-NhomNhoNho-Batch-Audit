# TK-1 · lo6: mọi box bay cao hơn mặt đường khoảng 0,44 m

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang (nặng)
- **Trạng thái:** mở
- **Kiểu:** L-Z (từng box là E2)
- **Hiện tượng:** Đáy box cao hơn mặt đất LiDAR: trung vị +0,52 m với Car (n=128), +0,56 m với Cyclist (n=59). Năm lô còn lại chỉ +0,03 đến +0,21 m. Đáy Car −1,23 m so với chuẩn −1,74 m.
- **Bằng chứng:**
  - `batch_report.json`: lo6, `batch_rule_base`, base_minus_ground_car 0.518, base_minus_ground_cyclist 0.555.
  - `flags.csv`: 70 % box lo6 bị cờ E2 (lô khác 13–41 %).
  - `audit_log.csv` dòng 32–35: P1 mở 4 box trong CVAT, xem view bên, cả 4/4 box cao hơn vật thể.
- **Ví dụ:** s01f43:p10 (Car, pp_id 185, +0,53 m), s03f57:p16 (Car, pp_id 261, +0,53 m), s01f43:p7 (Cyclist, pp_id 620, +0,56 m), s05f41:p6 (Car, pp_id 909, +1,11 m).
- **Tác động:** Cả 192 box của lô, mọi class, ở mọi khoảng cách (Car < 15 m: 91 % bị cờ E2). Nếu Release bản gốc, mọi box đều phải sửa độ cao.
- **Đề nghị:** Kiểm tra calib chiều cao LiDAR (extrinsic z) của lô này trước khi chạy model. Thêm bước kiểm "trung vị đáy box − mặt đất" cho mỗi lô trước khi giao.
- **Đã làm:** `lo6_fixed.json` = hạ cả lô `--dz -0.44`. Sau sửa: Car +0,08 m, Cyclist +0,12 m, script hết cảnh báo. Còn lại: các box lệch lẻ, ví dụ s05f41:p6 vẫn cao khoảng 0,67 m sau sửa, cần sửa riêng.
