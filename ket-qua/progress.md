# Tiến độ Day 24 · 11/12/2026

## Cập nhật · Hồ sơ mô phỏng

- Đã dựng thêm 20 snapshot trên 24 frame từ bản tác giả và LiDAR cục bộ. Mỗi dòng có `provenance=mo_phong_lidar`.
- Hai audit mô phỏng có 7 và 4 dòng. Đã lập guideline v1, phiếu đề xuất, báo cáo từng vòng, số đo script và cổng QC.
- QC5 rút 60 hộp và sàng lọc 24 frame bằng LiDAR. Đối chiếu ngoại tuyến sau đó xác minh 2 ca E5 Cyclist nặng ở L4 `s03f46` và `s03f47`, loại 3 ứng viên ở `s03f48` và còn 227 ứng viên chờ. Quyết định cho bộ K2 mô phỏng là [Rework](decision.md).
- Đã đối chiếu ngoại tuyến 6/6 cờ E6 của L1 trên nhiều góc camera. Cả 6 ca chờ phân xử trên CVAT, ưu tiên #8024 và #8035. Xem [ghi chú L1](review_L1_r1_T.md).
- Đã lập [báo cáo Gold](gold_report.md) với các trường chính thức chờ Coach, và [PDF 5 slide](present.pdf). Các lượt kiểm CVAT thực tế vẫn ở trạng thái ghi trong phần lịch sử bên dưới.
- `labkit` đạt kiểm tra cấu trúc ở cả `round-1`, `qc` và `submit`. Đã đối chiếu ID của 60 mẫu với bản K2, 6 mã băm và số trang PDF.
- Đối chiếu đầu nhánh với fork ngày 11/12/2026. T2, T3 và T4 chưa có commit mới chứa snapshot K1/K2 hoặc audit trực tiếp.

## Lịch sử trước khi mô phỏng

## Đã có

- Lịch 4 người, 4 phần việc, 24 frame và lịch đổi K1/K2 vòng 2.
- Snapshot r0 và snapshot tác giả T vòng 1 cho L1–L4.
- Đề xuất guideline v0 của T1; nhóm chưa ghi nhận phê duyệt cuối.
- Sprint script sáu luật và báo cáo QC hiện có trong `checks.py` và `script_report.md`.
- Danh sách 453 cờ tự động theo snapshot/frame/ID đã gom vào `flags_r1_precheck.csv`; mọi dòng đều đánh dấu chưa xác nhận thủ công.
- Lần fetch GitHub ngày 11/12 chưa thấy snapshot K1/K2, audit hoặc vòng 2 mới từ các nhánh thành viên.

## Snapshot tác giả vòng 1

| Phần | T | r0 | r1 T | Giữ | Sửa | Xóa | Thêm | Chi phí sửa | So với vẽ mới |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 | T1 · Phong | 148 | 142 | 111 | 29 | 8 | 2 | 18,9 | tiết kiệm 86,7% |
| L2 | T2 · Núi | 168 | 109 | 81 | 10 | 77 | 18 | 46,1 | tiết kiệm 57,7% |
| L3 | T3 · Trường | 250 | 251 | 245 | 5 | 0 | 1 | 3,5 | tiết kiệm 98,6% |
| L4 | T4 · Long | 230 | 37 | 29 | 5 | 196 | 3 | 64,3 | cao hơn vẽ mới 73,8% |

Các số giữ/sửa/xóa/thêm và chi phí dùng `scripts/prelabel.py cost` để so r0 với bản T. Đây là phép đo công sửa, không phải điểm độ đúng. L2 có 109 hàng trong CSV nhưng sprint QC chỉ xét 103 hộp có tâm trong 50 m.

## QC tự động trên snapshot hiện có

| Phần | Cờ r0 | Cờ r1 T | Ghi chú |
| --- | ---: | ---: | --- |
| L1 | 51 | 13 | 6 cờ điểm thưa E6 còn lại ở T |
| L2 | 61 | 25 | 20 cờ E2 cần xem nền/đáy |
| L3 | 104 | 99 | Chủ yếu E2; bản T3 có ghi chú bàn giao chi tiết |
| L4 | 100 | 0 | Không còn cờ trong sáu luật; vẫn phải kiểm vật thiếu và rà 196 lượt xóa |

Cờ script là gợi ý để kiểm trên đúng snapshot/frame/ID. Không dùng cờ làm audit, không suy ra precision/recall khi audit chưa có.

## Còn thiếu để hoàn tất lab

1. K1 kiểm và xuất `r1_L1_K1.csv` đến `r1_L4_K1.csv` trên CVAT của từng tác giả.
2. K2 kiểm sau K1, xuất đủ `r1_L1_K2.csv` đến `r1_L4_K2.csv`; lập `audit_log_r1.csv` rồi chạy checkpoint vòng 1.
3. Chốt guideline v0 sau khi nhóm thống nhất; xác nhận các ca E6 L1, các cờ và trường hợp thiếu vật.
4. Viết mục tiêu vòng 2 trước khi chạy; thực hiện bốn phần việc, đổi K1/K2 theo `schedule_r2.csv`, lưu 12 snapshot r2 và `audit_log_r2.csv`.
5. Chạy lại sprint evaluation trên audit đã đối chiếu; hoàn thiện `guideline_v1.md`, báo cáo thành viên, biểu mẫu CR và hồ sơ QC5.
6. Khóa bốn snapshot `r2_L<n>_K2.csv`, lấy mẫu QC5 và hoàn thiện memo/slide, Gold report theo số Coach công bố; chạy các checkpoint và nộp URL fork lên LMS.

## Phần Phong cần tiếp tục

| Vai trò | Phần | Tình trạng |
| --- | --- | --- |
| T · vòng 1 | L1 | Snapshot có; chờ K1/K2 xác nhận 6 cờ E6 và rà vật thiếu |
| K1 · vòng 1 | L4 | Đã đối chiếu sơ bộ ngoại tuyến 6 ảnh mosaic; chưa hoàn tất lượt K1 trên CVAT của Long, chưa xuất snapshot |
| K2 · vòng 1 | L3 | Chờ Long hoàn tất K1 và xuất `r1_L3_K1.csv` trên CVAT của Trường |
| T · vòng 2 | L1 | Chờ L1 K2 và guideline v1 được chốt |
| K1 · vòng 2 | L3 | Chờ bản T vòng 2 của Trường |
| K2 · vòng 2 | L4 | Chờ K1 vòng 2 của Núi |

CVAT 2.83 của Phong hiện đã chạy ở cổng 8080; task 107 có đúng sáu frame L1. Đối chiếu chỉ đọc cho thấy live task có 72 shape so với 142 hàng trong `r1_L1_T.csv`: 71 ID trùng, 1 shape mới và 1 shape thay đổi. Bản live được giữ riêng trong `local/`; chưa xác định đây là lượt K1 hay một bản đang làm dở, nên chưa xuất thành snapshot K1 và không ghi đè snapshot T. CVAT trên máy Trường (URL cổng 8094 trong ghi chú bàn giao L3) không truy cập được từ phiên này; task L4 trên máy Long cũng chưa được kiểm tra trực tiếp. Lượt L4 K1 vì vậy chưa hoàn tất trên CVAT của Long. Mosaic ngoại tuyến chỉ dùng để chuẩn bị rà, không đưa ảnh vào fork.

## Kết quả checkpoint · 11/12/2026

- `round-1`: còn thiếu `audit_log_r1.csv` và 8 snapshot K1/K2 của L1–L4.
- `qc`: còn thiếu guideline v1, `audit_log_r2.csv`, 12 snapshot vòng 2, hai bảng QC5 và `decision.md` hoặc `qc5.pdf`.
- `submit`: ngoài các mục trên, còn thiếu `cr_form.csv`, hai báo cáo thành viên, `gold_report.md` và `present.pdf`.

Các checkpoint chỉ kiểm tra cấu trúc hồ sơ. Không tạo file rỗng thay cho lượt kiểm, quyết định QC5 hoặc số liệu Gold chưa có bằng chứng.
