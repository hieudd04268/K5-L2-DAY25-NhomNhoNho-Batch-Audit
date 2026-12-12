# Pre-label có tiết kiệm công không · Nhóm NhomNhoNho

Frame Day 24 đã đo: s01f18 (lô L4 của nhóm ở Day 24) · pre-label: `local/pp_L4.json` của Day 24, cắt còn frame s01f18 (31 box) · bản Day 24 v1: `ket-qua/snapshots/r1_L4_T.csv` của Day 24 (13 box ở s01f18) · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv <bản so> --frame s01f18`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | — (chưa làm lượt sửa tay riêng trên CVAT; đo trực tiếp với bản Day 24 v1) | — | — | — | — |
| pre-label → Day 24 v1 | 8 | 4 | 19 | 1 | 8,7 |
| bản bạn sửa → Day 24 v1 | — (chưa có snapshot sửa tay riêng) | — | — | — | — |

Vẽ mới toàn bộ tốn 1 × số box = 13. Sửa pre-label tốn 8,7, nên tiết kiệm được 13 − 8,7 = 4,3 công (33 %). Phần lớn công sửa đến từ việc xóa 19 box ma (5,7 trên tổng 8,7). Tiết kiệm ít vì model vẽ dư nhiều.

Một lỗi `checks.py` Day 24 bắt được: đáy lệch mặt đất > 0,3 m (`R_DAY` → E2, recall 93,3 % ở Day 24) và box ma ít điểm (`R_PTS` < 5 điểm → E6) hoặc trùng hộp (`R_DUP`). Một lỗi nó bỏ sót: box ma/nhầm class vẫn đủ ≥ 5 điểm LiDAR (ví dụ `p13`, `p20`, `p28` gắn Cyclist lên Pedestrian/Car/nhiễu) và quay ngược 180° (`R_AXIS` tính theo modulo 180° nên recall E1 = 0 %).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s01f18 | p1 | Car | 0,95 | Cách xe 11 m, trùng khớp box Car ở v1 (tâm lệch 0,00 m, cùng kích thước) |
| s01f18 | p2 | Car | 0,95 | Cách xe 6,5 m, trùng khớp box Car ở v1 |
| s01f18 | p17 | Car | 0,42 | Score thấp nhưng vẫn trùng khớp v1; vật ở rất gần (1,3 m), nhiều điểm LiDAR |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s01f18 | p13 | Cyclist | 0,54 | Box gần nhất ở v1 cách 12,9 m (là Pedestrian): box ma (E6) |
| s01f18 | p20 | Cyclist | 0,34 | Box gần nhất ở v1 cách 14,3 m: box ma (E6) |
| s01f18 | p28 | Cyclist | 0,18 | Score thấp, box gần nhất ở v1 cách 13,1 m (là Car): box ma (E6) |

Tôi tin model ở Car trong khoảng 0–30 m: 7/11 box Car ở gần khớp đúng v1, trong khi Car ở xa hơn 30 m chỉ khớp 3/9. Tôi không tin Cyclist: 0/8 box Cyclist khớp một Cyclist ở v1. Model lấy Pedestrian, Bus hoặc nhiễu thành Cyclist.
