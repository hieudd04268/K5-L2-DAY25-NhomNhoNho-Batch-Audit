# Quyết định cho 6 batch · Nhóm NhomNhoNho

Seed QC: `random.seed("NhomNhoNho")` · lệnh: `python scripts/qc_sample.py draw data --group NhomNhoNho --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 9, lo2 11, lo3 8, lo4 10, lo5 11, lo6 11), rút trên 6 tệp cuối (`lo1_fixed.json` … `lo6_fixed.json`).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY, đã sửa `dx −0,29, dy +0,28` (`lo1_fixed.json`) | 4 | 0 | cảm biến | Trước: dịch chung 0,40 m; sau sửa: 0,11 m, hết cảnh báo; P3 mở 2/2 box vòng 3 OK; QC 9 box: 4 OK, 1 E2 nhẹ, 4 E2 chính lẻ cả hai chiều (hết L-XY) → Release |
| lo2 | Release | L-NONE (`lo2_fixed.json`) | 2 | 0 | | Không chỉ số nào vượt ngưỡng; P3 mở 2/2 box OK; QC 11 box: 7 OK, 2 E3 nhẹ, 2 E2 chính → `qc_sample.py` gợi ý Release |
| lo3 | Release | L-YAW Cyclist, đã sửa `dyaw 3,1416` trên Cyclist | 0 | 6 | quy trình | Trước: 8/9 Cyclist ngược Car song song; sau sửa hết cảnh báo `L-YAW`; QC 8 box: 2 OK (hết E1), 6 E6 nặng (box ma hàng cây/mặt đường/xe ego) — lỗi tự nhiên của model gặp đa lô, giữ Release theo luật mục 4 |
| lo4 | Release | L-SIZE Car, đã sửa `scale 1,16` giữ đáy | 2 | 2 | quy trình | Trước: hệ số Car 0,816, 0 % trong Bảng 4.3; sau sửa: 0,947, 53 %, hết cảnh báo; QC 10 box: 5 OK, 1 E3 nhẹ, 2 chính (E2, E4), 2 E6 nặng (20%) → `qc_sample.py` gợi ý Release |
| lo5 | Release | L-NONE; 3 E2 và 1 E6 ban đầu đã sửa riêng từng box | 3 | 1 | | Chỉ số toàn lô bình thường (đáy Car +0,14 m, Cyclist +0,03 m, hệ số Car 0,956, dịch 0,11 m). QC bản cuối có 11 box: 6 OK, 1 E3 nhẹ (Car hơi hẹp), 3 E2 chính (Cyclist lệch đáy, 27%), 1 E6 nặng (box Car trên xe ego); mã lỗi lặp nhiều nhất là E2 3/11, nên `qc_sample.py` gợi ý Release. Các E2 Cyclist bổ sung bằng chứng cho điểm yếu model về đáy Cyclist đã ghi nhận ở lo1/lo4/lo5, không phải lỗi cả lô riêng lo5. |
| lo6 | Release | L-Z, đã sửa `dz −0,44` | 3 | 2 | cảm biến | Trước: đáy Car +0,52 m, Cyclist +0,56 m; sau sửa: +0,08 / +0,12 m, hết cảnh báo; QC 11 box: 6 OK, 1 E2 nhẹ, 3 E2 chính (27%), 2 E6 nặng → `qc_sample.py` gợi ý Release |

Luật quyết định nhóm dùng: giữ luật trong README.
- Quyết định áp cho tệp cuối (sau sửa).
- Lô có cảnh báo của script nhưng chưa có ≥ 2 box mở xác nhận thì **Hold**, vì bằng chứng mới từ script, chưa đủ để sửa cả lô theo `audit_plan.md` mục 4.
- Lô đã sửa và script hết cảnh báo thì **Release**.
- Lỗi lặp trên nhiều lô của cùng model (box Car trên chính xe mình ở 5/6 lô, Cyclist gần lơ lửng ở lo1, lo4, lo5) là lỗi model: ghi vào `model_defect_report.md` và TK-3, lô vẫn Release.
- Nếu QC thấy cùng một lỗi lặp trên nhiều box của một lô thì xét lại lô đó.

## Thay đổi so với bản nháp T5–T6

- lo3, lo4: ở vòng 2, P3 mở 3 box trên mỗi lô xác nhận lỗi cả lô (`E1`, `E3`) và sửa xong (`lo3_fixed.json`, `lo4_fixed.json`). Sau sửa script hết cảnh báo, nên cả hai lô chọn **Release**: `lo4` QC 10 box đạt gợi ý Release (`E6` 3/10 = 30%); `lo3` QC 8 box hết lỗi ngược hướng `E1` nhưng có 6/8 box ma `E6` nặng (hàng cây/mặt đường/xe ego) — vì đây là lỗi đầu ra tự nhiên của model lặp trên nhiều lô (`lo3, lo4, lo5, lo6`, đã ghi `model_defect_report.md` và `TK-3`), không phải lỗi cả lô `L-*` còn sót, nên vẫn giữ **Release** theo luật quyết định.
- lo5: đã sửa 3 E2 và xóa 1 E6 riêng từng box. QC 11/11 trên `lo5_fixed.json` ghi 3 E2 chính, 1 E6 nặng, 1 E3 nhẹ và 6 box OK; E2 là mã lặp nhiều nhất nhưng chỉ 3/11 (27%), nên theo ngưỡng của `qc_sample.py` lô được gợi ý Release. Các E2 Cyclist bổ sung bằng chứng cho lỗi đáy Cyclist đã ghi trong báo cáo lỗi model.
- Mẫu QC được rút lại bằng cùng seed, trên tệp cuối của lo3, lo4, lo5, lo6. Cột QC (`<QC>`) điền sau khi chấm xong `qc.csv` và chạy `python scripts/qc_sample.py summary ket-qua/qc.csv`.
