# Guideline v0 · Day 24

Quang tổng hợp từ guideline Lab 14 để nhóm dùng chung. Bản chờ nhóm xác nhận; thay `NHOM` bằng mã nhóm khi chốt. Mỗi người làm đúng 6 frame được giao, xét vật có tâm cách LiDAR tối đa 50 m trên mặt phẳng ngang. Vẽ cuboid dạng **Shape**.

| Class | Gán cho |
| --- | --- |
| Car | Xe con chở người: sedan, SUV, jeep, van/minivan chở người; taxi, xe cảnh sát, cấp cứu thân xe con. |
| Truck | Bán tải, xe tải, van chở hàng, xe ben, đầu kéo, xe công trình. Rơ-moóc là Truck, vẽ hộp riêng với đầu kéo. |
| Bus | Xe buýt, xe khách lớn, minibus chở khách, xe buýt nối toa. |
| Pedestrian | Người đi bộ ở mọi tư thế, kể cả người dắt xe đạp hoặc xe máy. Không gán người trong ô tô, tượng hay mannequin. |
| Cyclist | Xe đạp, xe đạp điện, xe máy, xe tay ga, xe ba bánh có người lái/ngồi trên xe. Một hộp bao cả người và xe. Xe hai bánh dựng không có người: không vẽ. |

| Rule ID | Quy tắc |
| --- | --- |
| [R-NHOM-01] Che khuất | Bật `occluded` khi vật bị vật khác che một phần. Hộp vẫn bao cả phần bị che có thể suy luận được. |
| [R-NHOM-02] Thưa điểm | Thấy khoảng 15–20% thể tích vật thì vẽ. Ít hơn chỉ vẽ khi camera rõ hoặc hình dạng đủ nhận ra; nếu không, bỏ qua và ghi lý do. Không dùng số điểm ít để tự kết luận hộp ma. |
| [R-NHOM-03] Hướng | Căn vạch đỏ ngắn (+X của hộp) theo hướng di chuyển; vật đứng yên thì theo đầu xe hoặc hướng mặt người. Xem camera để phân biệt đầu/đuôi. |
| [R-NHOM-04] Đáy | Đáy chạm mặt đường, không lơ lửng hoặc chìm. Nếu kích thước đúng mà đáy sai, dịch cả hộp lên/xuống rồi kiểm lại. |
| [R-NHOM-05] Car/Truck | Bán tải và van chở hàng → Truck; van chở người → Car; minibus chở khách → Bus. Không rõ công năng thì ghi ca cần hỏi, tránh đoán chỉ theo kích thước. |
| [R-NHOM-06] Độ khít | Bao đủ vật, gồm gương/thùng và phần bị che suy luận được; không bao dư sang nền hoặc vật khác. Khi căn hộp, theo Lab 14: sai số Car/Truck/Bus ±5%; Pedestrian/Cyclist ±10%. Bảng 4.3 của Lab 14 chỉ để tham chiếu. |
| [R-NHOM-07] Kiểm trước khi lưu | Top: tâm, dài, rộng, hướng. Side/Front: cao và đáy. So camera để chốt lớp và hướng. Rà hết frame tìm vật thiếu, xóa hộp thừa/trùng; Save trước khi xuất CSV. |

**Ghi lỗi theo Day 24:** E1 sai hướng (>30° đến 90°: chính; >90°: nặng); E2 đáy lệch >0,30 m: chính; E3 một chiều lệch >15% hoặc ngoài khoảng Bảng 4.3: chính; E4 sai lớp: chính, riêng Pedestrian/Cyclist là nặng; E5 thiếu vật trong 50 m: nặng nếu ≤30 m, còn lại chính; E6 hộp ma: chính; E7 lệch tâm: chính; E8 sai che khuất: nhẹ. Các ngưỡng ghi lỗi Day 24 không thay mức độ khít cần căn theo Lab 14.

Ca chưa rõ ghi frame, ID/vị trí vật, điều chưa chắc và dấu hiệu quan sát được để hỏi nhóm/Coach. Mỗi lượt lưu → xuất snapshot → ghi audit → chuyền máy. Phần L2 vòng 1: Quang → Trại → Hương; vòng 2: Quang → Hương → Trại.

Nguồn: [Lab 14 — docs/GUIDELINE.md](https://github.com/VinUni-AI20k/K5-L23-Day14-PointPillars-Prelabel/blob/main/docs/GUIDELINE.md), mục 1–5; mã lỗi theo `docs/lab-day24.html`, mục 8.1. Nhóm kiểm lại trên 2 frame trước khi chốt. Người xác nhận: chưa ghi.
