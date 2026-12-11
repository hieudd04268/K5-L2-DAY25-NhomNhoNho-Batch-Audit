# Quyết định cho 6 batch · Nhóm NhomNhoNho

Seed QC: `random.seed("NhomNhoNho")` · lệnh: `python scripts/qc_sample.py draw data --group NhomNhoNho --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (lo1 9, lo2 11, lo3 8, lo4 10, lo5 11, lo6 11), rút trên tệp cuối (lo6 = `lo6_fixed.json`, các lô khác = pre-label gốc).

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Hold | L-XY (script, chưa mở box) | <QC> | <QC> | cảm biến | Dịch chung (−0,29; +0,28) = 0,40 m, n=192; lô khác 0,04–0,11 m |
| lo2 | Release | L-NONE | <QC> | <QC> | | Không chỉ số nào vượt ngưỡng; đáy Car +0,08 m, hệ số 1,00, dịch 0,04 m |
| lo3 | Hold | L-YAW Cyclist (script, chưa mở box/camera) | <QC> | <QC> | quy trình | 8/9 Cyclist ngược Car song song (lô khác 0–0,50); chiều làn 0,85 (lô khác 0,08–0,51) |
| lo4 | Hold | L-SIZE Car (script, chưa mở box) | <QC> | <QC> | quy trình | Hệ số Car 0,816 (lô khác 0,94–1,00); 0 % Car trong Bảng 4.3 (lô khác 51–69 %) |
| lo5 | Release | L-NONE | <QC> | <QC> | | Đáy Car +0,14 m, Cyclist +0,03 m, hệ số 0,956, dịch 0,11 m |
| lo6 | Release | L-Z, đã sửa `dz −0,44` | <QC> | <QC> | cảm biến | Trước: đáy Car +0,52 m, Cyclist +0,56 m; P1 mở 4/4 box E2; sau sửa: +0,08 / +0,12 m, script hết cảnh báo |

Luật quyết định nhóm dùng: giữ luật trong README.
- Quyết định áp cho tệp cuối (sau sửa).
- Lô có cảnh báo của script nhưng chưa có ≥ 2 box mở xác nhận thì **Hold**, vì bằng chứng mới từ script, chưa đủ để sửa cả lô theo `audit_plan.md` mục 4.
- Lô đã sửa và script hết cảnh báo thì **Release**.
- Lỗi lặp trên nhiều lô của cùng model (box Car trên chính xe mình ở 5/6 lô, Cyclist gần lơ lửng ở lo1, lo4, lo5) là lỗi model: ghi vào `model_defect_report.md` và TK-3, lô vẫn Release.
- Nếu QC thấy cùng một lỗi lặp trên nhiều box của một lô thì xét lại lô đó.
