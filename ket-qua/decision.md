# QC5 · Rework · Lô mô phỏng 999DoaHong

**Ngày 11/12/2026.** Lô gồm 24 frame của L1–L4 với 539 hộp ở bốn bản K2 vòng 2, trong đó 533 hộp có tâm ≤50 m. Bản mô phỏng được khóa bằng SHA256 của bốn snapshot, lịch vòng 2 và guideline v1. Xem [mã băm từng tệp](replay_summary.json).

| Hạng mục | Kết quả |
| --- | --- |
| Mẫu duy nhất trong 50 m | 60 hộp, 15 mỗi phần việc, seed 24 |
| Phủ lớp và khoảng cách | 39 Car, 17 Cyclist, 2 Pedestrian, 2 Bus. Có 13 hộp trên 30 đến 50 m. |
| Frame khó chọn cho mô phỏng | s04f16, s02f15, s01f43, s03f48. Lấy ít nhất 6 hộp mỗi frame này. Danh sách frame bẫy do Coach chỉ định chưa được cung cấp. |
| Hộp xác minh đầy đủ trên camera/CVAT | 0/60. Cả 60 dòng mang trạng thái chờ xác nhận. |
| Sàng lọc tự động | 24/24 frame được so footprint r0 với v1. Trong 231 ứng viên ban đầu, đã xác minh 1 ca và loại 3 ca. Còn 227 ứng viên chờ phân xử, gồm 158 ở ≤30 m và 69 ở trên 30 đến 50 m. |
| E5 đã xác minh ngoại tuyến | 2 ca nặng trên 2 frame L4. Một ca đến từ danh sách r0 và một ca phát hiện khi rà camera. Quét camera toàn bộ 24 frame vẫn còn dở. |

| Frame | Bằng chứng Cyclist | Cự ly ước lượng | Khoảng cách từ cụm điểm đến footprint v1 gần nhất |
| --- | --- | ---: | ---: |
| L4 `s03f46` | Cam07 và cam08 thấy người ngồi lái xe máy trắng. 89 điểm LiDAR chiếu lên thân ở hai góc. | 6,96 m | 8,04 m |
| L4 `s03f47` | Cam07 và cam01 thấy người ngồi lái xe máy trắng. 84 điểm LiDAR chiếu lên thân ở hai góc. Vùng này từng có đề xuất Car #873 ở r0. | 9,46 m | 5,46 m |

## Cách lấy mẫu và quyết định

Mỗi phần việc chọn frame có nhiều ứng viên E5 nhất trong số frame có ít nhất 6 hộp, ưu tiên frame thưa nếu bằng nhau. Rút ngẫu nhiên 6 hộp ở frame đó. Bổ sung Truck/Bus và hộp trên 30 m khi có, rồi rút các hộp còn lại đến đủ 15. So khóa frame/ID/lớp với đúng bộ K2 vòng 2.

**Rework** theo [mục 8.5](../docs/lab-day24.html#khuon-qc5). Mỗi ca E5 đã xác minh trong 30 m đủ để yêu cầu sửa lô. Lượt đối chiếu chiếu LiDAR lên ảnh bằng hiệu chuẩn của sequence_03. Trên ảnh gốc cam07, vùng thân dùng để đo là x 1010–1060 px, y 505–595 px và dải 6–8 m cho `s03f46`, rồi x 535–562 px, y 544–615 px và dải 9–10 m cho `s03f47`. Cự ly là khoảng cách ngang từ LiDAR đến trung vị XY của cụm điểm thân.

Khi sửa trên CVAT, thêm hộp Cyclist bao người và xe ở cả hai frame, xuất snapshot theo đúng lượt, khóa lại bộ K2 và chạy lại QC5. Bảng [mẫu cuboid](qc5.csv) còn 60 ca chờ xác minh. [Nhật ký quét frame](qc5-frames.csv) ghi nguồn đối chiếu và các ca còn chờ. QA lead của nhóm ký quyết định cho bộ CVAT chính thức sau khi có đầy đủ lượt kiểm.
