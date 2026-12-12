# Báo cáo cá nhân · Day 25 — Batch Audit

| Thông tin | Nội dung |
| --- | --- |
| Họ và tên | Doãn Thị Phương Thảo |
| MSSV | 2A202603255 |
| Nhóm / Lớp | NhomNhoNho / L2B |
| Vai trò | P2 — phụ trách script kiểm tra và sửa cả lô |
| Phân công | Vòng 1: lo3, lo4; vòng 2: lo1, lo2; vòng 3: lo6 |
| Repo nhóm | [K5-L2-DAY25-NhomNhoNho-Batch-Audit](https://github.com/hieudd04268/K5-L2-DAY25-NhomNhoNho-Batch-Audit) |

## 1. Phần việc và kết quả cá nhân

Mục tiêu của bài lab là phát hiện lỗi có tính hệ thống trong pre-label PointPillars bằng số liệu, xác nhận trên một số mẫu, sửa hàng loạt có kiểm soát và kiểm định chất lượng sau sửa. Theo [TEAM.md](../../TEAM.md), em phụ trách kỹ thuật P2, quản lý dữ liệu chung và task CVAT của lo1, lo2.

- Chuẩn bị môi trường Python và giải mã đầy đủ 6 lô, gồm 36 frame và 1.092 cuboid.
- Chạy script starter, phân tích 516 cờ cấp box; thử nghiệm bản cải tiến và phối hợp với thành viên nhóm tích hợp bản script chính thức.
- Kiểm tra checkpoint `script` và push bốn tệp T3 lên GitHub tại commit [`fbd2e8e`](https://github.com/hieudd04268/K5-L2-DAY25-NhomNhoNho-Batch-Audit/commit/fbd2e8e).
- Phân tích lo3 và lo4 ở vòng 1; đề xuất phép sửa yaw và kích thước để P3 xác nhận.
- Tạo task CVAT `D25-NHOMNHONHO-lo1` (ID 20, 220 box) và `D25-NHOMNHONHO-lo2` (ID 21, 145 box), import đủ 365 box, không bỏ qua box nào. CVAT Server 2.74.1 vẫn chưa đạt yêu cầu phiên bản 2.83.x trở lên, dù tạo task thành công với SDK 2.83.0.
- Chạy `fix_lot.py` sửa thử 220 box của lo1, không xóa box. Đối chiếu số liệu của 10 mẫu được phân công ở vòng 2 và vòng 3.
- Checkpoint `audit` đã đạt về cấu trúc. Việc xác nhận trực tiếp 10 mẫu P2 chưa được ghi nhận (`opened=N`); vì vậy em chưa coi kết quả sửa thử là kết quả nghiệm thu.

## 2. Phiếu cá nhân theo mẫu Day 25

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công nhưng có nhiều box dư. | Kết quả nhóm tại s01f18: 31 box pre-label, 13 box v1; công sửa 8,7 so với vẽ mới 13, tiết kiệm 33,1%. | Hai phép so sánh với bản sửa trực tiếp của học viên chưa được đo; cần bổ sung nếu có dữ liệu. |
| Vòng 1 · lo3 | Nghi L-YAW trên Cyclist. | 8/9 cặp ngược hướng Car (89%); chỉ số chiều làn 17/20 (85%). | P3 đã xác nhận ba Cyclist ngược hướng; sửa yaw +3,1416 rad; P4 cần xác minh hai mẫu khác. |
| Vòng 1 · lo4 | Nghi L-SIZE trên Car. | 135 Car, kích thước trung vị 3,54 × 1,49 × 1,27 m; hệ số 0,816; 0% đạt Bảng 4.3. | P3 xác nhận ba Car quá nhỏ; scale 1,16 và giữ đáy. Cần P4 xác minh sau sửa. |
| Vòng 2 · lo1 | Hold — nghi L-XY nhưng chưa đủ bằng chứng trực tiếp. | Dịch chung (-0,29; +0,28) m, độ lớn 0,40 m (192 mẫu đo); sửa thử còn 0,11 m. | Bốn mẫu đều là Cyclist, cần xác định đúng đối tượng và chiều lệch trước khi sửa chính thức. |
| Vòng 2 · lo2 | Chưa thấy lỗi cả lô; đề xuất giữ nguyên. | Độ dịch 0,04 m; đáy Car +0,079 m so với đất; hệ số kích thước 1,004. | Kiểm tra các lỗi lẻ và đủ bốn mẫu vòng 2; không suy ra mọi box đều đúng. |
| Vòng 3 · lo6 | Phép hạ Z cải thiện thống kê, chưa xác minh đạt hai mẫu. | Đáy Car 0,518 → 0,078 m; Cyclist 0,555 → 0,115 m. Mẫu p16 có nguy cơ bị hạ quá mức. | Xem s05f41:p16 và s03f57:p4 trên bản sửa; báo lại P1/P3 trước khi chấp nhận. |
| Một cảnh báo script mà tôi cho là nhầm | L-Z ở lo3 trong starter chưa đủ căn cứ kết luận lỗi cả lô. | Chỉ 7 Pedestrian, trung vị đáy -1,73 m so với tham chiếu -1,46 m. Bản mới đo mặt đất cục bộ và chỉ kết luận với class đủ mẫu. | Phân biệt lỗi lẻ với lỗi cả lô; không chỉ dựa vào độ cao tuyệt đối. |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo2, s02f22:p8 (Car): đổi từ dự kiến giữ sang cần kiểm tra lại, chưa xác nhận phải sửa. | 255 điểm; tâm điểm trừ tâm box (+1,69; -0,09) m, đáy +0,18 m. | Đối chiếu camera và biên xe; chưa có bằng chứng cá nhân mở CVAT và sửa box này. |

## 3. Kết quả T1 và T3

### 3.1. T1 — Đo công sửa pre-label

Theo [prelabel_report.md](../../ket-qua/prelabel_report.md), nhóm chọn frame `s01f18` thuộc lô L4 Day 24 để đối chiếu với bản v1.

| Chỉ số | Kết quả nhóm |
| --- | ---: |
| Box pre-label | 31 |
| Box Day 24 v1 | 13 |
| Giữ nguyên | 8 |
| Sửa | 4 |
| Xóa | 19 |
| Thêm | 1 |
| Công sửa = 0,3 × 19 + 0,5 × 4 + 1 × 1 | 8,7 |
| Công vẽ mới | 13 |
| Công tiết kiệm | 4,3 (33,1%) |

Car gần có độ tin cậy cao hơn: 7/11 Car trong khoảng 0–30 m khớp bản v1, so với 3/9 Car ở xa hơn 30 m. Trong khi đó 0/8 Cyclist khớp Cyclist ở v1. Model có thể nhầm người, xe hoặc nhiễu thành Cyclist; không nên tin một box chỉ vì `pp_score` cao. Đây là số liệu T1 của nhóm, không phải một phép đo độc lập của em.

### 3.2. T3 — Phát hiện lỗi cả lô

| Lô | Box gốc | Cờ starter | Cờ script chính thức |
| --- | ---: | --- | --- |
| lo1 | 220 | L-Z | L-XY |
| lo2 | 145 | L-NONE | L-NONE |
| lo3 | 183 | L-Z | L-YAW |
| lo4 | 170 | L-Z | L-SIZE |
| lo5 | 182 | L-NONE | L-NONE |
| lo6 | 192 | L-Z | L-Z |
| **Tổng** | **1.092** | | |

Script xét 1.060 box trong phạm vi 50 m; 32 box ngoài phạm vi không được đưa vào thống kê. Có 516 cờ E cấp box, không đồng nghĩa với 516 box sai vì một box có thể có nhiều cờ.

| Quy tắc | Cách đo của bản script chính thức | Ngưỡng cảnh báo |
| --- | --- | --- |
| L-Z | Trung vị đáy box trừ mặt đất LiDAR cục bộ | Lệch trên 0,25 m so với mức bình thường của model |
| L-SIZE | Hệ số kích thước Car và tỷ lệ đạt Bảng 4.3 | Ngoài 0,87–1,10 hoặc tỷ lệ đạt dưới 30% |
| L-XY | Độ dịch chung giữa tâm điểm và tâm box, có xử lý thiên lệch do chỉ thấy mặt gần | Độ dịch trên 0,20 m |
| L-YAW | So Cyclist với Car song song gần nhất trong 8 m và chỉ số chiều làn | Tỷ lệ ngược trên 0,70 với ít nhất 8 cặp; hoặc chỉ số chiều làn Cyclist trên 0,75 (ít nhất 15 box), Car trên 0,60 (ít nhất 30 box) |

Các ngưỡng trên lấy từ [script_note.md](../../ket-qua/script_note.md). Một số ngưỡng khác kế hoạch ban đầu; cần ghi thay đổi và lý do vào phần cuối `audit_plan.md` theo quy định nhóm. Việc dùng mặt đất cục bộ giúp giảm cảnh báo L-Z nhầm ở nơi mặt đường không phẳng. Script không xác nhận được thiếu box hoặc sai class chỉ bằng thống kê kích thước và tọa độ.

## 4. Kết quả ba vòng T4

### 4.1. Vòng 1 — lo3 và lo4

| Lô | Bằng chứng trước sửa | Phép sửa của P3 | Kết quả sau sửa |
| --- | --- | --- | --- |
| lo3 | 89% cặp Cyclist–Car ngược hướng; chỉ số chiều làn 85% | Xoay 38 Cyclist thêm 3,1416 rad | Tỷ lệ ngược 11%; chỉ số chiều làn 15% |
| lo4 | Hệ số kích thước 0,816; 48/135 Car có cờ E3; 0% đạt Bảng 4.3 | Tăng dài, rộng, cao 1,16 lần cho 135 Car, giữ nguyên đáy | Hệ số 0,947; 53% đạt Bảng 4.3 |

P3 xác nhận lo3 bằng camera tại `s05f12:p4`, `s03f45:p2`, `s03f45:p34`; xác nhận lo4 trên CVAT tại `s04f27:p3`, `s04f27:p10`, `s03f52:p42`. Nhật ký còn ghi P3 mở lại một mẫu ở mỗi lô và đánh giá OK. Đây là kết quả của thành viên P3, không phải lượt mở của P2. Cần P4 xác minh độc lập ở vòng 3 trước khi kết luận cuối cùng.

### 4.2. Vòng 2 — lo1 và lo2

Số liệu dưới đây lấy từ phần ghi chú trong `audit_log.csv` của nhóm. Tất cả tám mẫu vẫn có `opened=N`. Các chênh lệch tâm điểm không nhất thiết bằng sai số tâm thật của vật thể.

| Lô | Frame:box | Class | Điểm LiDAR | Δx / Δy (m) | Đáy − đất (m) | Nhận xét sơ bộ |
| --- | --- | --- | ---: | ---: | ---: | --- |
| lo1 | s01f59:p12 | Cyclist | 205 | -0,29 / +0,35 | +0,82 | Cùng chiều lệch; cần xác nhận đúng đối tượng. |
| lo1 | s01f59:p33 | Cyclist | 115 | -0,18 / +0,31 | +0,47 | Cần phân biệt Cyclist với vật ven đường. |
| lo1 | s03f49:p7 | Cyclist | 158 | -0,40 / +0,35 | +0,12 | Có dấu hiệu lệch tâm cùng chiều. |
| lo1 | s01f59:p18 | Cyclist | 77 | -0,41 / +0,29 | +0,50 | Mẫu ngẫu nhiên, cần kiểm tra class và đáy. |
| lo2 | s05f28:p4 | Car | 1.380 | -1,28 / -0,42 | -0,32 | Nghi đáy thấp, cần kiểm tra trực tiếp. |
| lo2 | s01f05:p24 | Car | 443 | -1,12 / -0,33 | +0,03 | Đáy gần mặt đất; có thể chỉ thấy một mặt xe. |
| lo2 | s03f33:p3 | Truck | 101 | -0,37 / +0,53 | -0,35 | Cần xác nhận mặt đất và hình dạng xe. |
| lo2 | s02f22:p8 | Car | 255 | +1,69 / -0,09 | +0,18 | Cần kiểm tra độ phủ và vị trí box. |

**lo1:** Em đã chạy phép sửa thử:

```powershell
python scripts/fix_lot.py data/lo1/prelabel.json --out ket-qua/lo1_fixed.json --dx -0.29 --dy 0.28
```

Lệnh sửa 220 box, không xóa box. Bản thử được chuyển vào `local/lo1_fixed_trial.json`. Theo số liệu sửa thử trong `script_note.md`, độ dịch chung giảm từ 0,40 xuống 0,11 m (72,5%). Tuy nhiên cả bốn mẫu đều là Cyclist và chưa xác nhận chắc đúng đối tượng. Dịch tâm không giải quyết lỗi sai class hoặc box ma. Em đề xuất Hold, chưa nộp bản thử như phép sửa chính thức. Nguyên nhân cảm biến trong chẩn đoán nhóm hiện vẫn là giả thuyết.

**lo2:** Không có cờ cấp lô; độ lệch tâm ở các mẫu không cùng chiều. Đề xuất giữ nguyên, xử lý lỗi riêng nếu xác nhận được. P3 đã ghi OK cho hai mẫu độc lập vòng 3 (`s04f12:p19`, `s01f44:p31`), nhưng bốn mẫu P2 chưa được xác nhận trực tiếp.

### 4.3. Vòng 3 — lo6

P1 xác nhận 4/4 mẫu bị E2 và sửa 192 box bằng `dz=-0.44`. Chỉ số trung vị của Car giảm từ 0,518 xuống 0,078 m; Cyclist từ 0,555 xuống 0,115 m. Script hết cờ L-Z.

| Mẫu P2 | Đáy − đất trước sửa (m) | Ước tính sau dịch (m) | Đánh giá sơ bộ |
| --- | ---: | ---: | --- |
| s05f41:p16, Car, pp_id 277 | +0,21 | -0,23 | Có nguy cơ đáy bị hạ quá mức; cần kiểm tra lại. |
| s03f57:p4, Car, pp_id 846 | +0,50 | +0,06 | Gần mặt đất hơn; cần xác nhận vẫn bao đúng xe. |

Hai giá trị sau dịch được tính bằng số đo gốc trừ 0,44 m, giả định mặt đất tham chiếu không đổi. Đây không phải số đo mới xác nhận trên CVAT. Nhóm đang ghi Release cho lo6; em đề xuất chưa chấp nhận kết quả vòng 3 cho đến khi kiểm tra hai mẫu độc lập. Không tự sửa phán quyết của nhóm khi chưa thống nhất.

## 5. Điều thay đổi và điều còn phân vân

Ban đầu em dự kiến chấp nhận phép dịch XY ở lo1 vì thống kê sau sửa giảm rõ. Sau khi đối chiếu các mẫu, em nhận thấy chúng đều là Cyclist và có trường hợp đáy cao bất thường. Nếu đối tượng bị gán nhầm, dịch chuyển cả lô không giải quyết đúng nguyên nhân. Vì vậy em đổi đề xuất sang Hold, cần xác nhận class và chiều lệch. Với lo6, em cũng nhận ra việc chỉ số trung vị cải thiện không bảo đảm mọi box riêng lẻ đều đạt.

Đây là thay đổi đề xuất sau đối chiếu số liệu, chưa phải kết luận từ một lượt mở CVAT hay từ đáp án Coach. Em chưa có dữ liệu đối chiếu T7. Điều em còn phân vân là phạm vi áp dụng phép dịch XY và mức hạ Z đối với các box vốn đã gần mặt đất.

## 6. Exit ticket

**Câu 1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã L-* và một số đo đủ để người khác xác minh kết luận của bạn.**

Lỗi một box là sai sót riêng của một đối tượng, còn lỗi cả lô là sai lệch có tính hệ thống, lặp trên nhiều box và thường cùng chiều. Ví dụ L-SIZE ở lo4: 135 Car có kích thước trung vị 3,54 × 1,49 × 1,27 m, hệ số 0,816 so với 0,94–1,00 ở các lô khác; 0% Car đạt Bảng 4.3. P3 mở ba Car và xác nhận đều quá nhỏ so với cụm LiDAR. Số liệu cấp lô kết hợp bằng chứng mẫu là cơ sở sửa hàng loạt; một cờ E3 đơn lẻ không đủ để kết luận.

**Câu 2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**

Em chạy lại cùng phép đo trên bản sửa, kiểm tra chỉ số có cải thiện và cảnh báo cấp lô có hết không, sau đó mở ít nhất hai box khác với mẫu vòng 2. Ví dụ lo6: đáy Car trừ mặt đất giảm từ 0,518 xuống 0,078 m sau `dz=-0.44`. Cần xem `s05f41:p16` và `s03f57:p4` trên `lo6_fixed.json`, kiểm tra đáy không nổi/chìm và vẫn bao đúng xe. Giữ phép sửa khi chỉ số cải thiện và mẫu xác minh đạt; nếu chỉ số xấu đi thì hoàn tác. Nếu bằng chứng còn mơ hồ thì giữ Hold và xem lại tham số thay vì ghi nhận đã đạt.

**Câu 3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**

Chọn **Hold** và giữ Hold đến khi nộp. Kiểm tra đủ 7 box của lô, bù mẫu từ các lô khác để đạt 60 nếu có thể. Ghi quyết định và lý do trong `decision.md`, ghi `qc_shortfall` trong `diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, đồng thời điền `root_cause` có căn cứ. Nếu cả sáu lô cộng lại không đủ 60 box, kiểm tra toàn bộ và ghi số thực tế vào `decision.md`.

## 7. Bằng chứng, tình trạng hoàn thành và tự đánh giá

| Tệp bằng chứng | Nội dung |
| --- | --- |
| [TEAM.md](../../TEAM.md), [audit_plan.md](../../ket-qua/audit_plan.md) | Phân công và điều kiện audit |
| [prelabel_report.md](../../ket-qua/prelabel_report.md) | Số liệu đo công sửa của nhóm |
| [batch_checks.py](../../src/batch_checks.py), [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv), [script_note.md](../../ket-qua/script_note.md) | Kết quả T3 và quy tắc phát hiện |
| [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) | Mẫu audit và kết quả sửa |
| [diagnosis.json](../../ket-qua/diagnosis.json), [decision.md](../../ket-qua/decision.md), [qc.csv](../../ket-qua/qc.csv) | Chẩn đoán, quyết định và QC |

Theo bản hồ sơ nhóm chốt tại `lock-d25`, cả nhóm đã sử dụng 24/40 lượt audit (dư 16 lượt so với hạn mức 40). Sau khi em đẩy `lo1_fixed.json` và `lo2_fixed.json`, báo cáo sau sửa (`batch_report_sau_sua.json`) hết toàn bộ cảnh báo cấp lô trên cả 6/6 lô; P3 đã xác minh vòng 3 `lo1` (2/2 OK) và nhóm đã hoàn tất 60/60 mẫu QC (có đối chiếu ảnh camera cho các box nghi vấn) để chốt **Release** cho cả 6 lô. Các nhận xét ở mục 4–5 là ghi chép trung thực theo thời điểm viết trước khi chốt QC cuối của nhóm.

**Tự đánh giá:** Em hoàn thành phần chuẩn bị dữ liệu, chạy và tích hợp script T3, phân tích vòng 1, tạo task và sửa thử lo1. Phần kiểm tra trực tiếp vòng 2–3 vẫn chưa hoàn tất. Bài học quan trọng là không đồng nhất cảnh báo script với lỗi đã xác nhận và không áp dụng sửa hàng loạt khi chưa có bằng chứng cùng chiều. Em cần cải thiện thao tác tìm box theo frame và `pp_id`, đối chiếu camera và cập nhật nhật ký đúng thời điểm.

**Sử dụng AI:** Em dùng ChatGPT để hỗ trợ hiểu code, soạn lệnh, phân tích số liệu và viết báo cáo. Các gợi ý được kiểm lại bằng kết quả chạy script và hồ sơ nhóm. Trong quá trình hỗ trợ đã có lần sử dụng biểu đồ LiDAR với AI; đây không phải bằng chứng audit chính thức và không phù hợp giới hạn chia sẻ dữ liệu trong RULES. Các bước tiếp theo chỉ sử dụng số liệu nhãn hoặc tài liệu được phép chia sẻ. Báo cáo này không chứa ảnh camera, dữ liệu LiDAR, pre-label gốc, calib hoặc mật khẩu.
