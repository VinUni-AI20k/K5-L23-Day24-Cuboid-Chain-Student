# Guideline v1 · Quang chốt đề xuất

Quang xác nhận chốt 3 đề xuất trong phiên làm việc ngày 10/12/2026. Người duyệt trong cr_form.csv ghi Quang; không ghi thay Dũng, Coach hoặc các thành viên khác. Nhóm dùng bản này khi thống nhất áp dụng cho vòng 2. Chưa có thông tin chọn đơn A/B của Coach, nên giữ phạm vi 50 m và 5 class, không tự siết còn 30 m hoặc tách Cyclist.

Mã nhóm chưa có trong hồ sơ, tạm giữ NHOM trong Rule ID. Vẽ cuboid Shape, xét bán kính ngang tối đa 50 m theo tâm vật; tọa độ/kích thước dùng mét, yaw dùng radian từ +x ngược chiều kim đồng hồ.

| Class | Gán cho |
| --- | --- |
| Car | Xe con chở người: sedan, SUV, jeep, van/minivan chở người; taxi, xe cảnh sát, cấp cứu thân xe con. |
| Truck | Bán tải, xe tải, van chở hàng, xe ben, đầu kéo, xe công trình. Rơ-moóc là Truck, vẽ hộp riêng với đầu kéo. |
| Bus | Xe buýt, xe khách lớn, minibus chở khách, xe buýt nối toa. |
| Pedestrian | Người đi bộ ở mọi tư thế, kể cả người dắt xe đạp hoặc xe máy. Không gán người trong ô tô, tượng hay mannequin. |
| Cyclist | Xe đạp, xe đạp điện, xe máy, xe tay ga, xe ba bánh có người lái/ngồi trên xe. Một hộp bao cả người và xe. Xe hai bánh dựng không có người: không vẽ. |

| Rule ID | Quy tắc |
| --- | --- |
| [R-NHOM-01] Che khuất | Bật `occluded` khi vật bị vật khác che một phần. Hộp vẫn bao cả phần bị che có thể suy luận được. Khi bật/tắt, ghi vật che và góc camera/LiDAR đã xem; không đồng nhất thưa điểm với che khuất. Chưa đủ bằng chứng thì chuyển phân xử. [DX-QUANG-02] |
| [R-NHOM-02] Thưa điểm | Thấy khoảng 15–20% thể tích vật thì vẽ. Ít hơn chỉ vẽ khi camera rõ hoặc hình dạng đủ nhận ra; nếu không, bỏ qua và ghi lý do. Không dùng số điểm ít để tự kết luận hộp ma. |
| [R-NHOM-03] Hướng | Căn vạch đỏ ngắn (+X của hộp) theo hướng di chuyển; vật đứng yên thì theo đầu xe hoặc hướng mặt người. Xem camera để phân biệt đầu/đuôi. |
| [R-NHOM-04] Đáy | Đáy chạm mặt đường, không lơ lửng hoặc chìm. Nếu kích thước đúng mà đáy sai, dịch cả hộp lên/xuống. Ghi z tâm và h trước/sau; kiểm cả đáy và nóc trên Side/Front. Nếu đổi chiều cao phải nêu bằng chứng về đáy và nóc. [DX-QUANG-03] |
| [R-NHOM-05] Car/Truck | Bán tải và van chở hàng → Truck; van chở người → Car; minibus chở khách → Bus. Không rõ công năng thì ghi ca cần hỏi, tránh đoán chỉ theo kích thước. |
| [R-NHOM-06] Độ khít | Bao đủ vật, gồm gương/thùng và phần bị che suy luận được; không bao dư sang nền hoặc vật khác. Khi căn hộp, theo Lab 14: sai số Car/Truck/Bus ±5%; Pedestrian/Cyclist ±10%. Bảng 4.3 của Lab 14 chỉ để tham chiếu. |
| [R-NHOM-07] Kiểm trước khi lưu | Top: tâm, dài, rộng, hướng. Side/Front: cao và đáy. So camera để chốt lớp và hướng. Trước khi xóa hộp nghi ma, kiểm camera và ít nhất hai góc LiDAR; xác định không có vật thật rồi ghi dấu hiệu, frame/ID vào audit. Rà vật thiếu và hộp trùng; Save trước khi xuất CSV. [DX-QUANG-01] |

**Ghi lỗi theo Day 24:** E1 sai hướng (>30° đến 90°: chính; >90°: nặng); E2 đáy lệch >0,30 m: chính; E3 một chiều lệch >15% hoặc ngoài khoảng Bảng 4.3: chính; E4 sai lớp: chính, riêng Pedestrian/Cyclist là nặng; E5 thiếu vật trong 50 m: nặng nếu ≤30 m, còn lại chính; E6 hộp ma: chính; E7 lệch tâm: chính; E8 sai che khuất: nhẹ. Các ngưỡng ghi lỗi Day 24 không thay mức độ khít cần căn theo Lab 14.

Ca chưa rõ ghi frame, ID/vị trí vật, điều chưa chắc và dấu hiệu quan sát được để hỏi nhóm/Coach. Mỗi lượt lưu → xuất snapshot → ghi audit → chuyền máy. Phần L2 vòng 1: Quang → Trại → Hương; vòng 2: Quang → Hương → Trại.


## Changelog đã được Quang xác nhận

| Đề xuất | Rule ID | Thay đổi | Căn cứ | Người duyệt |
| --- | --- | --- | --- | --- |
| DX-QUANG-01 | R-NHOM-07 | Thêm bước kiểm chứng và ghi dấu hiệu trước khi xóa hộp nghi ma. | Audit Hùng: E6 s04f05 #4837. | Quang |
| DX-QUANG-02 | R-NHOM-01 | Ghi vật che/góc quan sát khi đổi occluded, phân biệt che khuất và thưa điểm. | Audit Hương: 6 dòng E8 L3, 4 bật và 2 tắt. | Quang |
| DX-QUANG-03 | R-NHOM-04 | Ghi z và h trước/sau, kiểm cả đáy và nóc khi chỉnh hộp. | Audit Hùng: E2 s03f55 #5078, h 3,12 thành 3,45 m. | Quang |

Nguồn: guideline_v0.md theo docs/GUIDELINE.md của Lab 14; mã lỗi theo docs/lab-day24.html mục 8.1; các nguồn audit được ghi trong cr_form.csv. Việc chốt quy tắc không xác nhận thay kết quả kiểm nhãn hay độ đúng của từng ca audit.
