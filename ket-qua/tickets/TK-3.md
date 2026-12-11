# TK-3 · Model vẽ box Car lên chính xe thu dữ liệu

- **Mã:** TK-3
- **Batch:** lo1, lo3, lo4, lo5, lo6 (không có ở lo2)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6 (box ma), lặp ở 5/6 lô nên là lỗi của model, không phải lỗi cả lô
- **Hiện tượng:** 30 box Car có tâm cách LiDAR < 2,5 m, tức nằm trên chính xe mình: lo1 6, lo3 7, lo4 5, lo5 5, lo6 7. Gần như frame nào cũng có một box như vậy.
- **Bằng chứng:** Đếm bằng `src/batch_checks.py` trên `prelabel.json` gốc (tâm < 2,5 m, class Car), bảng trong `model_defect_report.md` mục 2. Day 24 nhóm đã thấy đúng lỗi này ở 18/18 frame (`gold_report.md` Day 24, nhận xét 3), và 3 box còn lọt vào bản v1.
- **Ví dụ:** lo1 s01f59:p40 (pp_id 233, tâm cách LiDAR 0,50 m), lo3 s04f59:p2 (pp_id 102, 0,57 m), lo1 s03f21:p1 (pp_id 404, 0,89 m, score 0,44).
- **Tác động:** Mỗi box phải xóa (0,3 công mỗi box), tổng khoảng 9 công trên 5 lô. Nếu Release mà không xóa, tập nhãn có một "xe" giả ở mọi frame.
- **Đề nghị:** Lọc điểm LiDAR thuộc thân xe (hộp quanh gốc tọa độ) trước khi đưa vào PointPillars, hoặc bỏ mọi box có tâm < 2,5 m sau khi suy luận.
- **Đã làm:** Chưa xóa, vì chưa mở box nào để xác nhận. Đề xuất mở 1 box (ví dụ lo1 s01f59:p40) rồi dùng `fix_lot.py --drop`.
