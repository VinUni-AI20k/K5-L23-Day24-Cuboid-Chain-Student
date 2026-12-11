# QC5 · HOLD · Lô mô phỏng 999DoaHong

**Ngày 11/12/2026.** Lô gồm 24 frame của L1–L4 với 539 hộp ở bốn bản K2 vòng 2, trong đó 533 hộp có tâm ≤50 m. Bản mô phỏng được khóa bằng SHA256 của bốn snapshot, lịch vòng 2 và guideline v1. Xem [mã băm từng tệp](replay_summary.json).

| Hạng mục | Kết quả |
| --- | --- |
| Mẫu duy nhất trong 50 m | 60 hộp, 15 mỗi phần việc, seed 24 |
| Phủ lớp và khoảng cách | 39 Car, 17 Cyclist, 2 Pedestrian, 2 Bus. Có 13 hộp trên 30 đến 50 m. |
| Frame khó chọn cho mô phỏng | s04f16, s02f15, s01f43, s03f48. Lấy ít nhất 6 hộp mỗi frame này. Danh sách frame bẫy do Coach chỉ định chưa được cung cấp. |
| Hộp xác minh đầy đủ trên camera/CVAT | 0/60. Cả 60 dòng mang trạng thái chờ xác nhận. |
| Quét ứng viên từ r0 | 24/24 frame được sàng lọc theo footprint r0. 231 ứng viên chờ phân xử, gồm 162 ở ≤30 m và 69 ở trên 30 đến 50 m. |
| E5 đã xác minh | 0 ca xác minh bằng camera. Tỷ lệ lỗi xác nhận hiện chưa tính được. |

## Cách lấy mẫu và quyết định

Mỗi phần việc chọn frame có nhiều ứng viên E5 nhất trong số frame có ít nhất 6 hộp, ưu tiên frame thưa nếu bằng nhau. Rút ngẫu nhiên 6 hộp ở frame đó. Bổ sung Truck/Bus và hộp trên 30 m khi có, rồi rút các hộp còn lại đến đủ 15. So khóa frame/ID/lớp với đúng bộ K2 vòng 2.

**Hold** theo mục 8.5 vì còn chờ phân xử mẫu và ứng viên E5. Kết quả sàng lọc chỉ tìm ứng viên quanh các hộp r0 không ghép được với v1. Để ký chính thức, QA lead đối chiếu 60 mẫu và quét camera toàn frame, gồm cả vùng r0 chưa từng có hộp. Xem trước các ứng viên ≤30 m, nhất là L4 s03f48. Nếu xác nhận một E5 nặng, quyết định chuyển sang Rework.

Các hàng chờ nằm trong [mẫu cuboid](qc5.csv) và [nhật ký quét frame](qc5-frames.csv). Người ký nghiệm thu thực tế chờ QA lead xác nhận.
