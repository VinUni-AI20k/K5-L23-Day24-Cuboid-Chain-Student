# Guideline v0 · nhóm Shrimp (L3)

Phạm vi: nhãn cuboid 3D, 5 lớp cố định **Car, Truck, Bus, Pedestrian, Cyclist**, chỉ gán trong 50 m. Mã lỗi E1–E8 theo hướng dẫn lab (E1 hướng, E2 đáy, E3 kích thước, E4 lớp, E5 thiếu vật, E6 hộp ma, E7 lệch tâm, E8 che khuất). Mỗi quy tắc có Rule ID và ngưỡng đo được.

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi |
| --- | --- | --- | --- |
| [R-HD-1] | Hướng đầu xe | Mũi tên hướng phải trùng chiều đầu xe nhìn thấy trên ảnh camera. Lệch > 90° là ngược đầu (nặng), 30°–90° là lệch hướng (chính). Xe chưa rõ đầu/đuôi: tìm đèn hậu hoặc kính chắn gió trên camera trước khi lưu. | E1 |
| [R-DAY-1] | Đáy chạm đường | Đáy hộp (z − h/2) cách mặt đường quá 0,3 m là lỗi. Hạ cả hộp ở góc Side, không kéo riêng cạnh đáy. Mặt đường lấy từ hàng điểm nền quanh hộp. | E2 |
| [R-CK-1] | Che khuất | Bật `occluded` khi vật bị che khoảng 15–20% trở lên theo quy tắc Day 13. Vật bị che vẫn vẽ đủ kích thước dự đoán, không vẽ thu nhỏ theo phần thấy. | E8 |
| [R-TD-1] | Thưa điểm | Hộp có dưới 5 điểm LiDAR chỉ giữ khi nhìn thấy vật rõ trên camera, ghi lý do trong audit. Ngược lại xóa (hộp ma). Vật ≤ 30 m có đủ điểm mà không có hộp là E5 nặng. | E5, E6 |
| [R-RL-1] | Ranh giới Car/Truck | Bán tải và van (dài ≤ 5,3 m, cao ≤ 2,1 m) gán Car. Dài > 5,3 m hoặc cao > 2,1 m gán Truck. Dài > 10 m gán Bus. Pedestrian và Cyclist phân biệt bằng xe đạp/xe máy dưới người. | E4 |
| [R-KT-1] | Kích thước | Dài, rộng, cao nằm trong khoảng của lớp (Bảng 4.3, dung sai 15%). Tâm hộp lệch cụm điểm > 0,3 m là E7. | E3, E7 |

Ca mơ hồ: ghi bằng chứng quan sát được vào audit và chuyển phân xử, không tự đổi quy tắc. Mã riêng E9, E10: chưa dùng ở v0.
