# Guideline v1 · nhóm Shrimp (L3) · đề xuất của TC

Phạm vi: nhãn cuboid 3D, 5 lớp cố định **Car, Truck, Bus, Pedestrian, Cyclist**, chỉ gán trong 50 m. Mã lỗi E1–E8 theo hướng dẫn lab (E1 hướng, E2 đáy, E3 kích thước, E4 lớp, E5 thiếu vật, E6 hộp ma, E7 lệch tâm, E8 che khuất). Mỗi quy tắc có Rule ID và ngưỡng đo được.

> Đây là bản đề xuất của TC. Bản chốt do TA giữ ở `ket-qua/guideline_v1.md`. Khác biệt so với v0 được đánh dấu **mới** hoặc **đổi**.

## Bảng quy tắc

| Rule ID | Chủ đề | Quy tắc đo được | Mã lỗi |
| --- | --- | --- | --- |
| [R-HD-1] | Hướng đầu xe | Mũi tên hướng phải trùng chiều đầu xe nhìn thấy trên ảnh camera. Lệch > 90° là ngược đầu (nặng), 30°–90° là lệch hướng (chính). Xe chưa rõ đầu/đuôi: tìm đèn hậu hoặc kính chắn gió trên camera trước khi lưu. | E1 |
| [R-DAY-1] | Đáy chạm đường | Đáy hộp (z − h/2) cách mặt đường quá 0,3 m là lỗi. Hạ cả hộp ở góc Side, không kéo riêng cạnh đáy. Mặt đường lấy từ hàng điểm nền quanh hộp (vành 2–4 m). **Đổi**: mặt đường không ổn định (độ lệch chuẩn z của điểm nền > 0,15 m) thì ghi audit "chưa kết luận" thay vì sửa. | E2 |
| [R-CK-1] | Che khuất | **Đổi (CR-L2-03)**: bật `occluded=1` khi không thấy rõ ≥ 1/3 thân vật trên cả camera lẫn BEV. Vẫn vẽ đủ kích thước dự đoán. Tiêu chí đạt: hai người kiểm độc lập cùng kết luận trên ≥ 90% hộp lấy mẫu. Ngưỡng "15–20%" của v0 bỏ vì không đo được trên ảnh. | E8 |
| [R-TD-1] | Thưa điểm | Hộp có dưới 5 điểm LiDAR chỉ giữ khi nhìn thấy vật rõ trên camera, ghi lý do trong audit. Ngược lại xóa (hộp ma). Vật ≤ 30 m có đủ điểm mà không có hộp là E5 nặng. | E5, E6 |
| [R-RL-1] | Ranh giới Car/Truck | Bán tải và van (dài ≤ 5,3 m, cao ≤ 2,1 m) gán Car. Dài > 5,3 m hoặc cao > 2,1 m gán Truck. Dài > 10 m gán Bus. Pedestrian và Cyclist phân biệt bằng xe đạp/xe máy dưới người. **Mới (CR-L2-01)**: xe tải nhỏ có cabin tách khỏi thùng (thùng hở hoặc kín) gán Truck dù dài ≤ 5,3 m và cao ≤ 2,1 m, khi camera thấy thùng sau cabin. Bán tải dân dụng thùng liền vẫn là Car. | E4 |
| [R-KT-1] | Kích thước | Dài, rộng, cao nằm trong khoảng của lớp (Bảng 4.3, dung sai ±15%). Tâm hộp lệch cụm điểm > 0,3 m là E7. **Mới (CR-L2-02)**: với Bus, |rộng hộp − rộng cụm điểm (p2–p98 theo trục ngang)| ≤ 0,2 m và rộng hộp trong 2,4–2,9 m. | E3, E7 |

## Bảng 4.3 · Kích thước tham chiếu (mét)

Dùng để kiểm kích thước có hợp lý không, nhất là khi vật thưa điểm. Point cloud và ảnh camera vẫn là bằng chứng chính. Ngoài khoảng dưới đây là nghi E3 (đo lại; nếu vật thật nằm ngoài khoảng thì ghi audit và chuyển phân xử).

| Loại | Class | Dài | Rộng | Cao |
| --- | --- | --- | --- | --- |
| Sedan, hatchback | Car | 3,8 – 5,0 | 1,70 – 1,90 | 1,40 – 1,60 |
| SUV, minivan, van chở người | Car | 4,4 – 5,3 | 1,80 – 2,10 | 1,65 – 2,10 |
| Bán tải | Truck | 5,2 – 6,2 | 1,85 – 2,10 | 1,80 – 2,00 |
| Xe tải hộp, xe tải nhẹ | Truck | 5,5 – 9,0 | 2,00 – 2,55 | 2,40 – 3,50 |
| Xe tải nặng, đầu kéo | Truck | 6,0 – 12,0 | 2,40 – 2,60 | 3,00 – 4,00 |
| Rơ-moóc sau đầu kéo | Truck | 8,0 – 16,0 | 2,50 – 2,60 | 3,50 – 4,10 |
| Rơ-moóc nhỏ (sau xe con) | Truck | 2,0 – 5,0 | 1,50 – 2,20 | 0,80 – 2,50 |
| Máy xúc, cần cẩu, xe lu | Truck | 4,0 – 12,0 | 2,00 – 3,20 | 2,50 – 4,00 |
| Xe buýt thường | Bus | 10,0 – 12,5 | 2,50 – 2,60 | 3,00 – 3,50 |
| Xe buýt nối toa | Bus | 17,0 – 18,5 | 2,50 – 2,60 | 3,00 – 3,40 |
| Người lớn | Pedestrian | 0,4 – 0,9 | 0,5 – 0,9 | 1,50 – 1,95 |
| Trẻ em | Pedestrian | 0,3 – 0,6 | 0,3 – 0,6 | 0,90 – 1,40 |
| Xe đạp có người | Cyclist | 1,6 – 1,9 | 0,50 – 0,70 | 1,60 – 1,90 |
| Xe máy có người | Cyclist | 1,8 – 2,3 | 0,70 – 0,95 | 1,40 – 1,80 |
| Xe ba bánh có người | Cyclist | 2,5 – 3,5 | 1,00 – 1,50 | 1,50 – 2,00 |

Ghi chú khi dùng bảng:
- Dung sai 15% tính trên từng chiều so với vật thật; bảng chỉ là khoảng tham chiếu, không thay việc đo trên Top/Side/Front.
- Bus của bộ VF có thể rộng tới ~2,90 m, ngoài khoảng trên: dùng dung sai ±15% quanh số đo thực thay vì bám cứng bảng, và ghi lý do trong `script_report.md` nếu script cờ nhiều Bus.
- Xe đỗ: kích thước vẫn theo bảng; hướng thì theo đầu xe (xem [R-HD-1]).

## Cách dùng bằng chứng số (thứ tự kiểm)

1. Chạy `checks.py` trên snapshot để lấy cờ.
2. Với mỗi cờ: đo cụm điểm của vật theo hệ hộp (vành 0,6 m; 0,3 m cho Pedestrian).
3. Cụm chính nằm trong hộp → cờ nhầm, ghi audit, không sửa.
4. Cụm chính lệch > 0,3 m theo trục dài/rộng → dời hộp theo cụm.
5. Đáy hở > 0,3 m và mặt đường ổn định → hạ/nâng hộp.
6. Không có điểm trong lòng hộp → xét E6 (hộp ma) hoặc E5 (thiếu hộp).
7. Chỉ khi số đo chưa kết luận được mới mở ảnh camera; ghi bằng chứng vào audit.

## Lý do các thay đổi (bằng chứng từ audit r1)

31 dòng audit vòng 1: E2 17 dòng (12 chính), E3 5, E4 4, E5 3, E8 1, E6 1.

- **CR-L2-01 (R-RL-1)**: 4 hộp Truck nằm trong ngưỡng Car nhưng đúng là xe tải có thùng (3 phần việc khác nhau), không hộp nào bị K1 đổi lại thành Car. Ngưỡng dài/cao một mình gây nhầm.
- **CR-L2-02 (R-KT-1, Bus)**: 7/9 hộp Bus rộng hơn cụm điểm ≥ 0,2 m, có hộp tới 3,18 m; audit L1 có 1 ca Bus rộng 3,87 m (thực tế ~2,5 m).
- **CR-L2-03 (R-CK-1)**: trên 350 hộp chỉ 2 hộp bật occluded (0,6%), tác giả T bật 0 hộp; ngưỡng "15–20%" không đo được nên mỗi người một chuẩn.
- **R-DAY-1**: E2 là mã lỗi nhiều nhất (17 dòng). Phần lớn sửa được từ mặt đường LiDAR, nhưng có ca mặt đường dao động nên cần ghi "chưa kết luận" thay vì sửa bừa.

Ca mơ hồ: ghi bằng chứng quan sát được vào audit và chuyển phân xử, không tự đổi quy tắc. Mã riêng E9, E10: chưa dùng ở v1.
