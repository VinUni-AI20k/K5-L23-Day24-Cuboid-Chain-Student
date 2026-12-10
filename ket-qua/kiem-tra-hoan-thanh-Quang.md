# Kiểm tra mức hoàn thành phần Quang

| Phần việc | Tình trạng hiện tại |
| --- | --- |
| Tác giả L2 vòng 1 và các bản T/K1/K2 | Đủ file: 46/46/55 hộp. K1 không phát hiện lỗi theo Trại; K2 có 9 E5, đã có audit chính thức. |
| K1 L1 và K2 L5 vòng 1 | Đủ file 98/75 hộp. Audit Quang có 14 dòng khớp audit chính thức. |
| L2 vòng 2 | Đủ T/K1/K2, 55 hộp mỗi bản; xác nhận giữ nguyên được Quang chuyển lại. |
| K1 L5 vòng 2 | Có file 68 hộp; cổng ready_to_handoff với 2 cờ E2/E3 giữ có lý do. Dũng K2 phân xử #3266; ứng viên E8 chưa xác nhận. |
| K2 L1 vòng 2 | Có file giữ nguyên 98 hộp từ bản K1 được Quang chuyển lại xác nhận Trại. |
| Guideline Owner | Đủ v0, 3 CR và v1 có changelog. Quang đã chuyển lại xác nhận cả nhóm thống nhất dùng v1. |
| r0 L2 | Có CSV rỗng do Quang cung cấp, tương ứng mô tả task ban đầu trống; thời điểm export ban đầu chưa xác nhận. |
| Báo cáo cải thiện | Đã chốt báo cáo: số đo vòng 2 tương ứng chưa có (null); tỷ lệ đạt mục tiêu bằng 0 theo RUBRIC.md. Có số cờ tự động bổ sung, không thay chỉ số người kiểm. |

Đã hoàn thiện hồ sơ và báo cáo cá nhân theo đầu vào hiện có. Cổng bàn giao L5 có đủ lý do cho hai cờ còn giữ. Dũng/K2 tiếp nhận phân xử #3266; số đo cải thiện chưa có được xử lý theo rubric. Mục thống nhất guideline đã có xác nhận dùng v1. QC5, Gold và trình bày cuối là hồ sơ chung, chưa coi là đã xong chỉ từ các file cá nhân.

## Kiểm tra audit L2

Nguồn chính thức: main 3c4502c, audit được Hùng bổ sung ở f44e1a2, tổng 67 dòng. Bản cũ 58 dòng chưa có L2 K2.

- L2 K1: 0 dòng lỗi là phù hợp với xác nhận Trại không phát hiện lỗi; giữ biên bản ở review_notes_r1.md, không tạo dòng lỗi giả.
- L2 K2: có 9 dòng E5, người kiểm Huong, lượt 3; gồm 3 nặng và 6 chính, đều da_sua=co. Các frame/ID khớp 9 hộp bổ sung.
- Không cộng lại bảng đo thử hoặc các file cá nhân vào bản 67 dòng nếu các ca đã có, tránh đếm hai lần.
