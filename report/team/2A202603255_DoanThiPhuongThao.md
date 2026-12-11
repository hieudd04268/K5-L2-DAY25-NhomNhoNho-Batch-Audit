# Báo cáo Day 25 — Doãn Thị Phương Thảo, 2A202603255

## 1. Kết luận trước

- Học viên Doãn Thị Phương Thảo, mã 2A202603255. Task cá nhân `D13-2A202603255` đã có Job và mở được giao diện 3D.
- Môi trường Windows 10, Chrome, CVAT Server 2.74.1. Script dùng SDK 2.83.0 và báo lệch phiên bản khi tạo task.
- Lệnh `dry` xác nhận đủ 10 frame, mỗi frame có 7 ảnh camera. Danh sách gồm `s01f00`, `s01f57`, `s02f29`, `s02f45`, `s03f08`, `s03f51`, `s04f14`, `s04f47`, `s05f08`, `s05f24`.
- Lần chạy `sync` đầu tiên xuất **54 cuboid**. Frame `s01f00` có **9 hộp**. Chín frame còn lại cùng có **5 hộp/frame**, đúng mức tối thiểu của đề. Phiếu tự kiểm đánh dấu **3/54 hộp**.
- Em đã dùng camera để đối chiếu lớp và hướng của vật. Phần cần kiểm kỹ nhất là độ cao đáy hộp, vì cả ba cảnh báo đều liên quan đến chênh lệch với mặt đường.

Trong khung 3D, kéo chuột trái để xoay, kéo chuột phải để dời cảnh và dùng con lăn để thu phóng. Để đặt cuboid, chọn lớp, chọn **Shape** rồi nháy đúp vào cụm điểm. Dùng **Top** để căn tâm, chiều dài, chiều rộng và yaw, rồi dùng **Side** và **Front** để căn chiều cao và đáy hộp. Bật **Cuboid orientation** để kiểm hướng và dùng `preview` để xem hình chiếu trên ảnh camera.

## 2. Đọc frame

Hệ trục VF đặt gốc tại LiDAR. Phía trước xe thu dữ liệu là `−y`, phía sau là `+y`, bên trái là `+x` và phía trên là `+z`. Theo tài liệu VF, cao độ mặt đường tham chiếu khoảng −1,7 m.

Ảnh minh chứng cần lưu gồm `t1-s01f00-3d.png`, `t1-s01f00-top.png`, `t1-s01f57-3d.png` và `t1-s01f57-top.png`. Hai ảnh nhìn từ trên cần đánh dấu phía trước, `+x` và `+y`.

| Frame | Hướng trên ảnh nhìn từ trên | Mặt đường | Vật xa nhất nhận ra (~m) | Loại vật thấy | Vật sau và hai bên | Cụm chưa đọc được |
|---|---|---|---|---|---|---|
| s01f00 | Trước xe ở dưới ảnh, +x sang phải, +y lên trên | Thấy các vòng quét mặt đường quanh tâm. [Xác nhận độ dốc tại chỗ] | [Vật và khoảng cách] | Xe con, xe buýt, người đi bộ theo Bảng A | Xe con trắng xuất hiện ở góc nhìn bên của cam05 và cam06. [Bổ sung phía sau từ cam09] | Dải ít điểm ngay sau xe gần tâm, nghi bóng che |
| s01f57 | Trước xe ở dưới ảnh, +x sang phải, +y lên trên | Thấy các dải điểm chạy dọc phần đường. [Xác nhận độ dốc tại chỗ] | [Vật và khoảng cách] | Nhiều xe con trước xe thu dữ liệu trong cam01 và cam03 | Cam05 thấy một xe con ở cạnh xe thu dữ liệu. [Bổ sung phía sau từ cam09] | Hai vệt điểm tách rời gần tâm, chưa rõ nguồn |

Camera cho thấy màu trắng của xe con, vạch sơn phân làn và chi tiết đầu hoặc đuôi xe. LiDAR cho thấy vị trí tương đối của các cụm điểm quanh gốc quét, sự chênh cao giữa vật và mặt đường khi nhìn ngang, và mật độ điểm khác nhau giữa các cụm. [Bổ sung hướng ngoài vùng camera nếu xác định được.]

| Frame xem lướt | Phía trước trên ảnh nhìn từ trên | Điều lạ nếu có |
|---|---|---|
| s02f29 | [Quan sát] | |
| s02f45 | [Quan sát] | |
| s03f08 | [Quan sát] | |
| s03f51 | [Quan sát] | |
| s04f14 | [Quan sát] | |
| s04f47 | [Quan sát] | |
| s05f08 | [Quan sát] | |
| s05f24 | [Quan sát] | |

## 3. Ba cuboid mẫu

| Vật | Ảnh | Frame, idx | Class | Yaw đúng | Đáy chạm đường | Đã đối chiếu ba góc và ảnh | So với bảng 4.3 |
|---|---|---|---|---|---|---|---|
| Xe con gần | t2-a-car.png | s01f00, [idx] | Car | | | | |
| Xe buýt hoặc xe tải | t2-b-bus-truck.png | s01f00, #4 nếu đúng hộp Bus mẫu | Bus | | | | |
| Người đi bộ hoặc xe hai bánh | t2-c-ped-cyclist.png | [Frame và idx của hộp trong ảnh mẫu] | [Pedestrian hoặc Cyclist] | | | | |

Theo thông báo của coach, bỏ qua lệnh tạo task chung bằng `--code`. [Điền các vật bỏ qua nếu có, gồm frame, vị trí và lý do như khó xác định lớp hoặc quá ít điểm.]

## 4. Bốn hiện tượng chất lượng

| Hiện tượng | Frame, ảnh, nguồn | Nguyên nhân giả thuyết | Dấu hiệu cần xác nhận trên point cloud | Ảnh hưởng khi gán |
|---|---|---|---|---|
| Bóng che | s01f00, task cá nhân, t4-1-bong-che.png | Xe gần có thể chắn tia LiDAR | Các vòng điểm bị ngắt thành một dải tối phía sau hộp đỏ gần tâm, theo hướng từ LiDAR qua xe | Đối chiếu camera trước khi suy ra phần bị khuất |
| Thưa ở xa | s01f00, task cá nhân, t4-2-thua-o-xa.png | Khoảng cách giữa các tia tăng theo cự ly | Hộp đỏ ngoài cùng trong cặp phía trên chứa cụm điểm trông rời hơn cụm sát gốc LiDAR | Kiểm tra biên và hướng trước khi căn hộp |
| Ít điểm bất thường | s01f00, task cá nhân, t4-3-phan-xa-thap.png | Có thể do phản xạ yếu, góc quét hoặc che khuất | Phần trên cụm điểm trong hộp đỏ giữa ảnh thưa hơn phần dưới | Xem thêm góc ngang và camera trước khi suy ra kích thước |
| Điểm lạ | s01f57, task cá nhân, t4-4-diem-la.png | Chưa rõ nguồn | Hai vệt điểm ngắn gần gốc LiDAR, tách khỏi các cụm xe trong góc nhìn đang xét | Đối chiếu camera và góc ngang trước khi đưa các điểm này vào hộp |

## 5. Số liệu và tự kiểm

Lấy số đo từ Bảng A và số điểm từ cột `points_in` trong phiếu tự kiểm. So độ cao đáy hộp với mặt đường tại vị trí vật.

| Frame, idx, class | z (m) | h (m) | z đáy = z − h/2 (m) | dist_m (m) | r = √(x²+y²+z²) (m) | yaw (°) | Nhận xét đáy |
|---|---|---|---|---|---|---|---|
| s01f00, #4, Bus | [CSV] | [CSV] | [CSV] | [CSV] | [Tính từ CSV] | [CSV] | Cờ tự kiểm báo đáy thấp hơn mặt đường ước tính 0,41 m |
| s01f00, #8, Pedestrian | [CSV] | [CSV] | [CSV] | [CSV] | [Tính từ CSV] | [CSV] | Cờ tự kiểm báo đáy thấp hơn 0,37 m |
| s04f47, #3, Cyclist | [CSV] | [CSV] | [CSV] | [CSV] | [Tính từ CSV] | [CSV] | Cờ tự kiểm báo đáy cao hơn 0,56 m |

- Gần nhất và xa nhất [ghi frame, idx, dist_m và r của từng hộp].
- Kích thước [ghi dài × rộng × cao của một xe con và một người hoặc xe hai bánh, so với bảng 4.3].
- Hướng [ghi yaw của xe cùng chiều và ngược chiều nếu có, so với hướng tham chiếu 270° và 90°].

| Frame, idx, class | dist_m (m) | points_in |
|---|---|---|
| [Cuboid 1] | | |
| [Cuboid 2] | | |
| [Cuboid 3] | | |
| [Cuboid 4] | | |

Theo slide, số điểm điển hình trên xe con giảm theo khoảng cách. [Đối chiếu với bốn hộp trong bảng sau khi có CSV.]

Ba cảnh báo của lần tự kiểm đầu tiên đều về độ cao đáy. Các chênh lệch trên là kết quả ước tính của script. [Sau khi xem preview và kiểm tra trên CVAT, ghi hai hộp đã sửa và lý do giữ các cảnh báo còn lại nếu có.]

**Kiểm chéo** · Chưa có kết quả được ghi nhận. [Nếu thực hiện, ghi MSSV bạn kiểm chéo, hai số đã đối chiếu và kết quả.]

## 6. Ý nghĩa của nhãn, cách dùng AI và điều còn chưa chắc

Nhãn 3D đo bằng mét để mô hình học vị trí và kích thước thật của vật trong không gian LiDAR. Vật thưa điểm cần quy tắc riêng vì khi chỉ thấy một phần nhỏ, biên, kích thước và hướng hộp rất dễ bị suy đoán sai.

- **Công cụ** · ChatGPT.
- **Câu hỏi** · Cách chuẩn bị dữ liệu, tạo task CVAT, đọc frame và viết báo cáo theo mẫu.
- **Cách sử dụng** · Dùng hướng dẫn để thực hiện từng bước và soạn bản nháp từ kết quả PowerShell và quan sát ban đầu. Điền số đo từ CSV sau khi kiểm hộp trong CVAT.

Điều cần xác nhận thêm là vị trí của các hướng trên ảnh nhìn từ trên xuống và cách ghép các cụm điểm thưa với vật trong ảnh camera.
