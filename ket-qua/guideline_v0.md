# Guideline v0 · Day 24

Bản đề xuất của Phong (T1) cho nhóm 999 Đóa Hồng. Chờ nhóm thống nhất và thử trên hai frame có pre-label trước khi chốt.

Mỗi vật đủ điều kiện có một cuboid dạng **Shape** trên từng frame. Xét vật có tâm cách LiDAR theo phương ngang **≤ 50 m**. Dùng đúng năm lớp **Car, Truck, Bus, Pedestrian, Cyclist**. Kiểm các mặt hộp ở Top, Side, Front và đối chiếu ảnh camera.

| Rule ID | Cách gán và kiểm |
| --- | --- |
| `[R-999DOAHONG-01]` | **Che khuất.** Bật `occluded` khi thấy vật khác che một phần đối tượng. Hộp vẫn bao phần thân có thể suy ra từ điểm và ảnh. Nếu chỉ thấy điểm thưa mà chưa thấy vật che, kiểm theo R-999DOAHONG-02 trước khi quyết định thuộc tính. Sai cờ là E8 nhẹ. |
| `[R-999DOAHONG-02]` | **Vật thưa điểm.** Dùng vùng 15–20% thể tích có thể nhận ra làm mốc quan sát. Dưới 15%, chỉ vẽ khi ảnh hoặc hình dạng điểm đủ để nhận ra lớp và suy ra phạm vi hộp. Ghi ca chưa chắc vào audit. Vật đủ điều kiện bị thiếu là E5 nặng ở ≤ 30 m và chính ở > 30–50 m. Hộp không có vật thật là E6 chính. |
| `[R-999DOAHONG-03]` | **Hướng.** So camera với trục `+X` của hộp. Căn theo hướng di chuyển, hoặc đầu xe hay mặt người khi đứng yên. Dùng chênh lệch góc nhỏ nhất trên vòng 360°. Mức đạt ≤ 30°, E1 chính khi > 30° đến 90°, E1 nặng khi > 90°. |
| `[R-999DOAHONG-04]` | **Đáy.** So `z_tâm − chiều_cao/2` với mặt đường tại vật ở góc Side. Khoảng cách tuyệt đối > 0,30 m là E2 chính. Ghi ca chưa chắc nếu mặt đường bị che. |
| `[R-999DOAHONG-05]` | **Lớp.** Đối chiếu ít nhất một dấu hiệu cấu tạo trên camera. Bán tải có thùng hàng và van chở hàng là Truck. Van chở người là Car. Người dắt xe hai bánh là Pedestrian, người đang ngồi hoặc lái là Cyclist với một hộp bao người và xe. Sai lớp là E4 chính, riêng nhầm Pedestrian và Cyclist là E4 nặng. |
| `[R-999DOAHONG-06]` | **Kích thước và tâm.** Căn cả sáu mặt theo cụm điểm và phần thân có thể suy ra. Sai trên 15% ở một chiều so với vật, hoặc ngoài khoảng tham chiếu Bảng 4.3, là E3 chính. Lệch tâm rõ qua các góc nhìn là E7 chính, với khoảng lệch > 0,30 m là dấu hiệu để kiểm. |

Trong audit, ghi frame, Rule ID hoặc số đo, dấu hiệu quan sát được và lý do xử lý. Dùng mã E1–E8 ở [Day 24 §8.1–8.2](../docs/lab-day24.html#khuon-ma-loi) và tra kích thước theo [Day 13, Bảng 4.3](https://github.com/VinUni-AI20k/K5-L23-Day13-PointCloud-Cuboid-Lab/blob/main/docs/GUIDELINE.md#3-b%E1%BA%A3ng-43--k%C3%ADch-th%C6%B0%E1%BB%9Bc-tham-chi%E1%BA%BFu-m%C3%A9t).
