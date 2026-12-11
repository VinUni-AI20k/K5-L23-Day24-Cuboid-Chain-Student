# Guideline v1 · nhóm Shrimp (L3)

> Bản chốt của TA (Lead). Chỉ áp dụng các thay đổi có đề xuất `da_duyet` trong `ket-qua/cr_form.csv`; mỗi thay đổi gắn mã đề xuất ở Changelog cuối file và đánh dấu **mới** hoặc **đổi** trong bảng. Đề xuất chưa có mã duyệt không nằm trong bản này.

Phạm vi: nhãn cuboid 3D, 5 lớp cố định **Car, Truck, Bus, Pedestrian, Cyclist**, chỉ gán trong 50 m. Mã lỗi E1–E8 theo hướng dẫn lab (E1 hướng, E2 đáy, E3 kích thước, E4 lớp, E5 thiếu vật, E6 hộp ma, E7 lệch tâm, E8 che khuất). Mỗi quy tắc có Rule ID và ngưỡng đo được.

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi |
| --- | --- | --- | --- |
| [R-HD-1] | Hướng đầu xe | Mũi tên hướng phải trùng chiều đầu xe nhìn thấy trên ảnh camera. Lệch > 90° là ngược đầu (nặng), 30°–90° là lệch hướng (chính). Xe chưa rõ đầu/đuôi: tìm đèn hậu hoặc kính chắn gió trên camera trước khi lưu. | E1 |
| [R-DAY-1] | Đáy chạm đường | Đáy hộp (z − h/2) cách mặt đường quá 0,3 m là lỗi. Hạ cả hộp ở góc Side, không kéo riêng cạnh đáy. Mặt đường lấy từ hàng điểm nền quanh hộp. | E2 |
| [R-CK-1] | Che khuất | **Đổi (CR-L2-03)**: bật `occluded=1` khi không thấy rõ ≥ 1/3 thân vật trên cả camera lẫn BEV. Vật bị che vẫn vẽ đủ kích thước dự đoán, không vẽ thu nhỏ theo phần thấy. Tiêu chí đạt: hai người kiểm độc lập cùng kết luận bật/tắt trên ≥ 90% hộp lấy mẫu. Ngưỡng "15–20%" của v0 bỏ vì không đo được trên ảnh. | E8 |
| [R-TD-1] | Thưa điểm | Hộp có dưới 5 điểm LiDAR chỉ giữ khi nhìn thấy vật rõ trên camera, ghi lý do trong audit. Ngược lại xóa (hộp ma). Vật ≤ 30 m có đủ điểm mà không có hộp là E5 nặng. | E5, E6 |
| [R-RL-1] | Ranh giới Car/Truck | Bán tải và van (dài ≤ 5,3 m, cao ≤ 2,1 m) gán Car. Dài > 5,3 m hoặc cao > 2,1 m gán Truck. Dài > 10 m gán Bus. Pedestrian và Cyclist phân biệt bằng xe đạp/xe máy dưới người. **Mới (CR-L2-01)**: xe tải nhỏ có cabin tách khỏi thùng (thùng hở hoặc kín) gán Truck dù dài ≤ 5,3 m và cao ≤ 2,1 m, khi camera thấy thùng sau cabin. Bán tải dân dụng thùng liền và van một khối vẫn là Car. | E4 |
| [R-KT-1] | Kích thước | Dài, rộng, cao nằm trong khoảng của lớp (Bảng 4.3 bên dưới, dung sai ±15%). Tâm hộp lệch cụm điểm > 0,3 m là E7. **Mới (CR-L2-02)**: với Bus, |rộng hộp − rộng cụm điểm LiDAR (p2–p98 theo trục ngang)| ≤ 0,2 m và rộng hộp trong 2,4–2,9 m. | E3, E7 |

## Bảng 4.3 · Kích thước tham chiếu (mét)

Dùng để kiểm kích thước có hợp lý không, nhất là khi vật thưa điểm. Point cloud và ảnh camera vẫn là bằng chứng chính. Ngoài khoảng dưới đây là nghi E3 (đo lại; nếu vật thật nằm ngoài khoảng thì ghi audit và chuyển phân xử).

| Loại | Class | Dài | Rộng | Cao |
| --- | --- | --- | --- | --- |
| Sedan, hatchback | Car | 3,8 – 5,0 | 1,70 – 1,90 | 1,40 – 1,60 |
| SUV, minivan, van chở người | Car | 4,4 – 5,3 | 1,80 – 2,10 | 1,65 – 2,10 |
| Bán tải dài hơn 5,3 m (≤ 5,3 m và ≤ 2,1 m cao là Car theo [R-RL-1]) | Truck | 5,3 – 6,2 | 1,85 – 2,10 | 1,80 – 2,10 |
| Xe tải hộp, xe tải nhẹ | Truck | 5,5 – 9,0 | 2,00 – 2,55 | 2,40 – 3,50 |
| Xe tải nặng, đầu kéo | Truck | 6,0 – 12,0 | 2,40 – 2,60 | 3,00 – 4,00 |
| Rơ-moóc sau đầu kéo | Truck | 8,0 – 16,0 | 2,50 – 2,60 | 3,50 – 4,10 |
| Rơ-moóc nhỏ (sau xe con) | Truck | 2,0 – 5,0 | 1,50 – 2,20 | 0,80 – 2,50 |
| Máy xúc, cần cẩu, xe lu | Truck | 4,0 – 12,0 | 2,00 – 3,20 | 2,50 – 4,00 |
| Xe buýt thường | Bus | 10,0 – 12,5 | 2,40 – 2,90 | 3,00 – 3,50 |
| Xe buýt nối toa | Bus | 17,0 – 18,5 | 2,40 – 2,90 | 3,00 – 3,40 |
| Người lớn | Pedestrian | 0,4 – 0,9 | 0,5 – 0,9 | 1,50 – 1,95 |
| Trẻ em | Pedestrian | 0,3 – 0,6 | 0,3 – 0,6 | 0,90 – 1,40 |
| Xe đạp có người | Cyclist | 1,6 – 1,9 | 0,50 – 0,70 | 1,60 – 1,90 |
| Xe máy có người | Cyclist | 1,8 – 2,3 | 0,70 – 0,95 | 1,40 – 1,80 |
| Xe ba bánh có người | Cyclist | 2,5 – 3,5 | 1,00 – 1,50 | 1,50 – 2,00 |

Ghi chú khi dùng bảng:
- Dung sai 15% tính trên từng chiều so với vật thật; bảng này chỉ là khoảng tham chiếu, không thay việc đo trên Top/Side/Front.
- Bus: rộng theo cụm điểm LiDAR trong 2,4–2,9 m ([R-KT-1], CR-L2-02); không bám cứng khoảng 2,50–2,60 m của v0.
- Xe đỗ: kích thước vẫn theo bảng; hướng thì theo đầu xe (xem [R-HD-1]).

Ca mơ hồ: ghi bằng chứng quan sát được vào audit và chuyển phân xử, không tự đổi quy tắc. Mã riêng E9, E10: chưa dùng ở v1.

## Gợi ý thứ tự kiểm (không bắt buộc, theo đề xuất của TC, đã chỉnh)

1. Chạy `checks.py` trên snapshot để lấy cờ.
2. Với cờ hình học (E2, E3, E7): đo cụm điểm của vật theo hệ hộp, cụm lệch > 0,3 m thì dời hộp, đáy hở > 0,3 m và mặt đường ổn định thì hạ/nâng hộp.
3. Với cờ lớp, hướng, thiếu vật, hộp ma (E1, E4, E5, E6): **luôn mở ảnh camera**. Số điểm không thay được ảnh: hộp ma trên hàng cây bên đường có hàng trăm đến hàng nghìn điểm.
4. Ghi bằng chứng ngắn (số đo hoặc camera nào) vào audit.

## Changelog v0 → v1

| Mã đề xuất | Rule ID | Thay đổi | Người duyệt |
| --- | --- | --- | --- |
| CR-L2-01 | R-RL-1 | Xe tải nhỏ có cabin tách khỏi thùng gán Truck dù trong ngưỡng Car; bán tải dân dụng thùng liền vẫn là Car | TA |
| CR-L2-02 | R-KT-1, Bảng 4.3 | Bus: rộng theo cụm điểm, 2,4–2,9 m, sai lệch ≤ 0,2 m (bảng Bus từ 2,50–2,60 sửa thành 2,40–2,90) | TA |
| CR-L2-03 | R-CK-1 | `occluded` khi không thấy rõ ≥ 1/3 thân vật; bỏ ngưỡng 15–20% | TA |

Làm rõ, không đổi quy tắc: dòng "Bán tải" của Bảng 4.3 ghi Truck mâu thuẫn với `[R-RL-1]` (bán tải ≤ 5,3 m và ≤ 2,1 m cao là Car). Dòng được đổi thành "Bán tải dài hơn 5,3 m", Truck.

Chưa áp dụng (chưa có đề xuất `da_duyet`, vòng 2 theo v0): đổi `[R-DAY-1]` ghi "chưa kết luận" khi mặt đường dao động (đề xuất trong `guideline_v1_de_xuat_TC.md`).
