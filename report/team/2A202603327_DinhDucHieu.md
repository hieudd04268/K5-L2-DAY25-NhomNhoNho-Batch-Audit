# Báo cáo cá nhân · Day 25

- **Họ và tên:** Đinh Đức Hiếu
- **MSSV:** 2A202603327
- **Mã vai:** P1, phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc; nhắc giờ và hạn Git
- **Nhóm:** NhomNhoNho · **Lớp:** L2B
- **Máy phụ trách:** `lo6`
- **Phân công T4 (nhóm 4 người):** vòng 1 `lo1`, `lo2` · vòng 2 `lo6` · vòng 3 `lo5`

## 1. Phần việc P1 đã thực hiện

- **Chuẩn bị:** lập repo nhóm, điền [TEAM.md](../../TEAM.md) (commit `76968c7`).
- **T1 · Đo công sửa pre-label** ([prelabel_report.md](../../ket-qua/prelabel_report.md), commit `552bd47`):
  - Trên frame `s01f18`, pre-label → Day 24 v1 có 8 giữ, 4 sửa, 19 xóa, 1 thêm. Công sửa 8,7 so với 13 nếu vẽ mới, tiết kiệm 33 %.
  - Car 0–30 m đáng tin (7/11 khớp v1). Cyclist không đáng tin (0/8 khớp).
- **T2 · Kế hoạch kiểm định** ([audit_plan.md](../../ket-qua/audit_plan.md), commit `ae042b9`, push trước hạn 15:00):
  - 4 giả thuyết L-Z, L-SIZE, L-YAW, L-XY, mỗi giả thuyết có điều kiện bác bỏ.
  - Bảng ngưỡng cho script và ngân sách 40 lượt mở box.
  - Luật kết luận lỗi cả lô: chỉ số vượt ngưỡng **và** ít nhất 2/3 box mở ra cùng lỗi, cùng chiều.
- **T4 · Vòng 1 (`lo1`, `lo2`):** đọc `batch_report.json`.
  - `lo1` có cảnh báo `L-XY`: lệch chung (−0,29; +0,28) = 0,40 m, n=192, trong khi các lô khác 0,04–0,11 m.
  - `lo2` là `L-NONE`: đáy Car +0,08 m, hệ số kích thước 1,00.
- **T4 · Vòng 2 (`lo6`, commit `0673358`):**
  - Mở 4 box trong CVAT: `s01f43:p10`, `s03f57:p16`, `s01f43:p7` và một box ngẫu nhiên `s05f41:p6`. Cả 4/4 đều cao hơn vật thể (E2, `ca_lo`), xem [audit_log.csv](../../ket-qua/audit_log.csv).
  - Sửa cả lô `dz −0,44` (192 box) thành `lo6_fixed.json` và ghi [fix_log.csv](../../ket-qua/fix_log.csv).
  - Sau sửa: đáy Car từ +0,52 m về +0,08 m, Cyclist từ +0,56 m về +0,12 m, script hết cảnh báo ([batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json)).
- **T4 · Vòng 3 (`lo5`):** mở 2 box ngẫu nhiên để xác minh, cả 2 đều là lỗi lẻ E2. Sửa riêng từng box bằng `--only`:
  - `s02f33:p12`: đáy +0,33 m, sửa `dz −0,33`, mức `nhe`.
  - `s02f33:p10`: đáy −0,40 m, sửa `dz +0,40`, mức `chinh`.
- **T5 · Báo cáo lỗi model và phiếu lỗi** (commit `734d1a3`): bản đầu của [model_defect_report.md](../../ket-qua/model_defect_report.md) và 3 phiếu [TK-1](../../ket-qua/tickets/TK-1.md) (lo6 L-Z), [TK-2](../../ket-qua/tickets/TK-2.md) (lo4 L-SIZE), [TK-3](../../ket-qua/tickets/TK-3.md) (box Car vẽ lên chính xe thu dữ liệu ở 5/6 lô). P3 sau đó cập nhật theo kết quả sửa lo3 và lo4.
- **T6:** rút mẫu QC bằng seed `NhomNhoNho`, soạn bản nháp [diagnosis.json](../../ket-qua/diagnosis.json) và [decision.md](../../ket-qua/decision.md). Sau T4, cập nhật lại:
  - rút lại QC trên tệp cuối của lo3, lo4, lo5, lo6;
  - điền `final_file` và số box đã mở;
  - chuyển lo3, lo4 sang Release theo luật nhóm;
  - viết [group_report.md](group_report.md).

## 2. Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm 33 % công, nhưng phần lớn công là xóa box ma | `s01f18`: 19 box phải xóa (5,7/8,7 công); Cyclist 0/8 khớp v1 | Lọc Cyclist score thấp trước khi giao nhãn |
| Lô của tôi ở vòng 1 (`lo1`, `lo2`) | `lo1` nghi `L-XY`; `lo2` không có lỗi cả lô | `lo1`: tâm điểm LiDAR lệch tâm box (−0,29; +0,28) = 0,40 m, Car và Cyclist cùng chiều; `lo2`: mọi chỉ số trong ngưỡng | Chuyển P2 mở box xác nhận `lo1` ở vòng 2 trước khi sửa |
| Lô của tôi ở vòng 2 (`lo6`) | `L-Z` cả lô, sửa `dz −0,44` | 4/4 box mở cao hơn vật thể; đáy Car +0,52 m, Cyclist +0,56 m, lô khác 0,03–0,21 m | Đã sửa; vòng 3 P2 mới đối chiếu số đo 2 box khác, chưa mở trong CVAT, nên cần QC trên bản sửa |
| Lô của tôi ở vòng 3 (`lo5`) | Không có lỗi cả lô, chỉ có lỗi lẻ | 2/2 box mở là E2 lẻ nhưng ngược chiều nhau (+0,33 m và −0,40 m), nên không phải lệch chung | Sửa từng box bằng `--only`, không sửa cả lô |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ E2 trên Cyclist gần ở `lo1` không phải `L-Z` cả lô | Cyclist < 15 m đáy +0,49 m, nhưng Car cùng lô bình thường; cùng hiện tượng lặp ở lo4, lo5 | Ghi là lỗi model trong `model_defect_report.md`, không hạ cả lô |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `lo5:s02f33:p12` (Car, 30 m, 137 điểm) | Rút ngẫu nhiên để xác minh, tưởng sẽ OK; mở ra thấy đáy cao hơn mặt đất 0,33 m, vượt ngưỡng 0,3 m | Sửa `dz −0,33` chỉ box này, ghi mức `nhe` |

**Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu:**
- Ban đầu nhóm dự kiến giữ `lo1` ở trạng thái `Hold` vì vòng 2 chưa mở box; sau khi P2 hoàn tất `lo1_fixed.json` (`dx −0,29; dy +0,28`), P3 xác minh 2/2 box vòng 3 (`s04f15:p22` từ 200 tăng lên 909 điểm, `s03f49:p26` đạt `OK`) và nhóm hoàn tất 60/60 QC (kèm đối chiếu camera cho 8 box nghi vấn), cả 6 lô đều đủ cơ sở chốt **Release** ở `lock-d25` với ngân sách 24/40 lượt.
- Điểm rút kinh nghiệm khi tự đối chiếu: ở T6 nếu chỉ đo bằng LiDAR sẽ dễ nhầm box ma nhiều điểm (thân cây/hàng rào/cột đèn) thành `E2` hoặc `OK` và bỏ sót `Bus` gắn nhầm `Car` (`lo1:s05f39:p32`); đối chiếu ảnh camera là bước bắt buộc.

## 3. Exit ticket

1. **Lỗi cả lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box nằm rải rác, mỗi box một chiều và một độ lớn khác nhau, nên phải sửa riêng từng box.
   - Lỗi cả lô lặp lại cùng chiều, cùng độ lớn trên cả một class hoặc cả lô, nên sửa được bằng một phép biến đổi chung.
   - Ví dụ **`L-Z` ở `lo6`**:
     - Trung vị (đáy box − mặt đất LiDAR) là +0,52 m với Car (n=128) và +0,56 m với Cyclist (n=59), trong khi 5 lô còn lại chỉ +0,03 đến +0,21 m.
     - 70 % box lo6 bị cờ E2, các lô khác 13–41 %.
     - Người khác kiểm lại bằng cách chạy `src/batch_checks.py` và đọc `base_minus_ground_car` của lo6 trong `batch_report.json`.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Tôi giữ phép sửa khi đủ hai điều kiện:
     - chạy lại script, chỉ số lỗi về trong ngưỡng và không chỉ số nào khác xấu đi;
     - ít nhất 2 box **chưa mở ở vòng 2** được người khác mở trên bản đã sửa và thấy đúng.
   - Thiếu một trong hai điều kiện thì hoàn tác.
   - Với `lo6`, sau `dz −0,44`, `base_minus_ground_car` từ 0,518 về 0,078 và Cyclist từ 0,555 về 0,115. Script hết cảnh báo. Phép `dz` chỉ dịch độ cao nên không đổi kích thước và yaw; sau sửa hệ số Car là 0,941 và 53 % Car trong Bảng 4.3, đều trong ngưỡng.
   - Ở vòng 3, P2 đối chiếu số đo `s05f41:p16` và `s03f57:p4`, nhưng chưa mở 2 box này trong CVAT (`opened=N` trong audit_log). Đây là điểm còn thiếu: bằng chứng xác minh trên bản sửa hiện đến từ QC, nơi P2 chấm 11 box lo6 trên `lo6_fixed.json`.
   - Box nào vẫn lệch sau khi sửa cả lô, như `s05f41:p6` (gốc +1,11 m), là lỗi lẻ: sửa riêng, không đổi phép sửa chung.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Lệnh `qc_sample.py` lấy hết 7 box của lô đó và bù từ lô khác cho đủ 60. Nhóm xem hết 7 box và chọn **Hold**, giữ Hold đến lúc nộp. Không được đổi sang Release ở `verdict_revised.json`.
   - Lý do ghi vào trường `qc_shortfall` của lô đó trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, và ghi lại trong `ket-qua/decision.md`.
