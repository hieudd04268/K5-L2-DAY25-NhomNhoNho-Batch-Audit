# TK-4 · lo5: lỗi lẻ đáy box Car và một box ma

- **Mã:** TK-4
- **Batch:** lo5
- **Mức:** chinh (đáng kể)
- **Trạng thái:** đã sửa từng box; theo dõi Cyclist gần riêng, chưa có bằng chứng lỗi cả lô
- **Kiểu:** E2 (3 box Car lệch đáy) và E6 (1 box ma)
- **Hiện tượng:** Các chỉ số tổng hợp không báo lỗi cả lô (đáy Car trung vị +0,14 m; hệ số kích thước 0,956), nhưng kiểm tra P4 tìm thấy ba box Car có đáy lệch mặt đất quá ngưỡng 0,3 m và một box Car không có xe thật tương ứng.
- **Bằng chứng:** `audit_log.csv` có các lần mở P4; `fix_log.csv` ghi bốn thay đổi giới hạn đúng từng box. `batch_report.json` xác nhận lo5 là `L-NONE`, không có độ lệch hệ thống để áp dụng phép sửa toàn lô.
- **Ví dụ:**
  - `s01f40:p9` (pp_id 676): đáy thấp hơn mặt đất 0,41 m, 536 điểm LiDAR, là xe thật (E2).
  - `s02f33:p10` (pp_id 964): đáy thấp hơn 0,40 m, 578 điểm, xe thật (E2).
  - `s02f33:p12` (pp_id 468): đáy cao hơn 0,33 m (E2 nhẹ).
  - `s04f13:p28` (pp_id 948): box nằm trên dải phân cách, không có xe trong cam01, chỉ có 2 điểm (E6).
- **Tác động:** Bốn box cần chỉnh hoặc xóa trong 123 Car ban đầu. Các lỗi có hướng đáy trái ngược nhau và chỉ xuất hiện ở mẫu box, nên sửa chung `dz` cho lo5 sẽ làm hỏng các box đúng.
- **Đề nghị:** Tiếp tục bắt cờ E2/E6 rồi xác nhận trên CVAT và camera trước khi sửa từng box. Rà riêng Cyclist gần: dưới 15 m có 4 box, 75 % bị cờ E2 và trung vị đáy +0,53 m; hiện chưa có box Cyclist nào được P4 mở để xác nhận, trong khi trung vị cả lô là +0,03 m.
- **Đã làm:** `lo5_fixed.json` chỉnh `dz +0,41` cho `s01f40:p9`, `dz +0,40` cho `s02f33:p10`, `dz -0,33` cho `s02f33:p12`, và xóa `s04f13:p28`. Sau sửa, ba đáy lần lượt về 0,00 m; xóa box ma giảm Car từ 123 xuống 122 và số cờ E6 từ 10 xuống 9. Không áp dụng hiệu chỉnh toàn lô.
