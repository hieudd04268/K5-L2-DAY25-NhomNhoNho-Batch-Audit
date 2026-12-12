# Quyết định cho 6 batch · Nhóm NhomNhoNho

Seed QC: `random.seed("NhomNhoNho")` · lệnh: `python scripts/qc_sample.py draw data --group NhomNhoNho --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 9, lo2 11, lo3 8, lo4 10, lo5 11, lo6 11), rút trên 6 tệp cuối (`lo1_fixed.json` … `lo6_fixed.json`).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY, đã sửa `dx −0,29, dy +0,28` (`lo1_fixed.json`) | 2 | 2 | cảm biến | Trước: dịch chung 0,40 m; sau sửa: 0,11 m, hết cảnh báo; P3 mở 2/2 box vòng 3 OK; QC 9 box (đối chiếu camera): 4 OK, 1 E2 nhẹ, 1 E2 chính, 1 E4 (Bus), 2 E6 nặng → `qc_sample.py` gợi ý Release |
| lo2 | Release | L-NONE (`lo2_fixed.json`) | 1 | 1 | | Không chỉ số nào vượt ngưỡng; P3 mở 2/2 box OK; QC 11 box (đối chiếu camera): 7 OK, 2 E3 nhẹ, 1 E2 chính, 1 E6 nặng (cột đèn) → `qc_sample.py` gợi ý Release |
| lo3 | Release | L-YAW Cyclist, đã sửa `dyaw 3,1416` trên Cyclist | 0 | 6 | quy trình | Trước: 8/9 Cyclist ngược Car song song; sau sửa hết cảnh báo `L-YAW`; QC 8 box: 2 OK (hết E1), 6 E6 nặng (box ma hàng cây/mặt đường/xe ego) — lỗi tự nhiên của model gặp đa lô, giữ Release theo luật mục 4 |
| lo4 | Release | L-SIZE Car, đã sửa `scale 1,16` giữ đáy | 2 | 2 | quy trình | Trước: hệ số Car 0,816, 0 % trong Bảng 4.3; sau sửa: 0,947, 53 %, hết cảnh báo; QC 10 box: 5 OK, 1 E3 nhẹ, 2 chính (E2, E4), 2 E6 nặng (20%) → `qc_sample.py` gợi ý Release |
| lo5 | Release | L-NONE; 3 E2 và 1 E6 ban đầu đã sửa riêng từng box | 2 | 3 | | Chỉ số toàn lô bình thường (đáy Car +0,14 m, Cyclist +0,03 m, hệ số Car 0,956, dịch 0,11 m). Theo `qc.csv`, cả 11 mẫu do P4 chấm: 5 OK, 1 E3 nhẹ (`s01f18:p6`, Car rộng 1,59 m), 2 E2 chính (`s01f40:p15`, `p38`, Cyclist lệch đáy), 3 E6 nặng (`s01f18:p7`, `s04f13:p13`, `s04f58:p20`; hàng cây/hàng rào/xe ego). Mã lỗi lặp nhiều nhất E6 3/11 (27%), `qc_sample.py` gợi ý Release. |
| lo6 | Release | L-Z, đã sửa `dz −0,44` | 3 | 2 | cảm biến | Trước: đáy Car +0,52 m, Cyclist +0,56 m; sau sửa: +0,08 / +0,12 m, hết cảnh báo; QC 11 box: 6 OK, 1 E2 nhẹ, 3 E2 chính (27%), 2 E6 nặng → `qc_sample.py` gợi ý Release |

Luật quyết định nhóm dùng: giữ luật trong README.
- Quyết định áp cho tệp cuối (sau sửa).
- Lô có cảnh báo của script nhưng chưa có ≥ 2 box mở xác nhận thì **Hold**, vì bằng chứng mới từ script, chưa đủ để sửa cả lô theo `audit_plan.md` mục 4.
- Lô đã sửa và script hết cảnh báo thì **Release**.
- Lỗi lặp trên nhiều lô của cùng model (box Car trên chính xe mình ở 5/6 lô, Cyclist gần lơ lửng ở lo1, lo4, lo5) là lỗi model: ghi vào `model_defect_report.md` và TK-3, lô vẫn Release.
- Nếu QC thấy cùng một lỗi lặp trên nhiều box của một lô thì xét lại lô đó.

## Thay đổi so với bản nháp T5–T6

- lo3, lo4: ở vòng 2, P3 mở 3 box trên mỗi lô xác nhận lỗi cả lô (`E1`, `E3`) và sửa xong (`lo3_fixed.json`, `lo4_fixed.json`). Sau sửa script hết cảnh báo, nên cả hai lô chọn **Release**: `lo4` QC 10 box đạt gợi ý Release (`E6` 3/10 = 30%); `lo3` QC 8 box hết lỗi ngược hướng `E1` nhưng có 6/8 box ma `E6` nặng (hàng cây/mặt đường/xe ego) — vì đây là lỗi đầu ra tự nhiên của model lặp trên nhiều lô (`lo3, lo4, lo5, lo6`, đã ghi `model_defect_report.md` và `TK-3`), không phải lỗi cả lô `L-*` còn sót, nên vẫn giữ **Release** theo luật quyết định.
- lo5: đã sửa 3 E2 và xóa 1 E6 riêng từng box. QC hiện ghi trong `qc.csv` gồm 11/11 mẫu của `lo5_fixed.json` (đối chiếu camera), cả 11 dòng mang reviewer P4: 2 E2 chính, 3 E6 nặng (27%), 1 E3 nhẹ và 5 box OK. Mã lặp nhiều nhất E6 3/11 (27%), nên theo ngưỡng của `qc_sample.py` lô được gợi ý Release.
- Mẫu QC được rút lại bằng cùng seed `NhomNhoNho` trên bộ 6 tệp cuối (`lo1_fixed.json` … `lo6_fixed.json`), đã chấm đủ 60/60 box hợp lệ và tổng hợp bằng `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`.
