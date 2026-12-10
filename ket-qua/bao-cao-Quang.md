# Bàn giao phần Quang · Day 24

## Hồ sơ đã làm

| Việc | Kết quả |
| --- | --- |
| Gán L2 vòng 1 | `r1_L2_T.csv`: 46 hộp trên 6 frame, gán thủ công. |
| Kiểm K1 L1 | Đã có `r1_L1_K1.csv`: 98 hộp, so với bản T 101 hộp. Đối chiếu được 18 hộp chỉnh hình học và 3 ID không còn trong K1. |
| Kiểm K2 L5 | `r1_L5_K2.csv`: giữ nguyên 75 hộp của K1 theo yêu cầu người dùng; đã kiểm cấu trúc CSV và dữ liệu số, không có lượt kiểm bằng mắt do công cụ thực hiện. |
| Audit riêng | `audit_log_r1_Quang.csv`: 21 ca thay đổi L1, có frame/ID và số trước/sau. Mã lỗi, mức và nguồn lỗi còn trống để người kiểm xác nhận; chưa tính 21 ca này thành 21 lỗi. |
| Guideline | v0 theo Lab 14; Quang đã xác nhận chốt 3 đề xuất trong `cr_form.csv`; guideline_v1.md đã ghi changelog và người duyệt Quang. |

## Bản K1 L2

File trên nhánh nhóm có hai bảng nối tiếp, lặp tiêu đề ở dòng 48: bảng đầu 46 hộp, bảng sau 55 hộp. Đã bỏ bảng đầu và tiêu đề lặp, giữ bảng sau 55 hộp. Nguyên bản task 52 còn tại `snapshots/doi-chieu/r1_L2_K1_task52.csv` và trong lịch sử Git.

Có 46 cặp cùng frame, class và hình học giữa bản task 52 và bản 55 hộp nhưng ID thay đổi. Bảng `snapshots/doi-chieu/L2_doi_chieu_ID.csv` nối các cặp duy nhất; 9 hộp bổ sung chưa được suy thành 9 lỗi E5. Hương cần dùng đúng bản đầu vào để xuất K2 L2.

## Kết quả chạy QC bổ sung

Đã chạy nguyên `checks.py` của nhóm, profile mặc định conservative, trên 10 snapshot T/K1 vòng 1 của L1-L5. Dữ liệu dùng 300 BIN từ Data-VF, chỉ giữ ở thư mục local bị Git bỏ qua. Không sửa nhãn tự động theo cờ.

- 7 luật được nạp. Có 165 cờ duy nhất, 3 cờ khớp audit.
- Audit đầu vào gồm 5 dòng Hùng và 7 dòng Hương. Có 11 lỗi đối chiếu được; 1 E3 ngoài 50 m được loại khỏi mẫu đo.
- Recall: 3/11 = 27,3%. Precision tối thiểu theo audit: 3/165 = 1,8%.
- E8: 3/6 lỗi audit được bắt. Các cờ không khớp chưa được kết luận là báo nhầm; còn phải xem đúng snapshot trên LiDAR/camera.
- Số này mô tả audit hiện có, chưa phải đánh giá toàn bộ lỗi của cả nhóm.

Đầu vào audit và kết quả đo được lưu trong `quang-qc/`. Các dòng Hương thiếu dấu đóng nháy đã được sửa cú pháp, không đổi nội dung ca. Nguồn snapshot: main ec3ff92, L3 K1 lấy từ nhánh huong c9d04d6; L2 K1 đã sửa bảng bị nối như mô tả trên.

## Còn cần chốt

1. Người kiểm xác nhận mã lỗi, mức và nguồn cho 21 ca L1 trong audit Quang.
2. Hương xuất `r1_L2_K2.csv`. Bản r0 L2 trước khi gán chưa được lưu, không tạo hồi tố để giả làm bản gốc.
3. Quang đã chốt 3 đề xuất; nhóm thống nhất mốc áp dụng guideline v1 và ghi riêng đơn đổi yêu cầu A/B nếu Coach công bố.
4. Vòng 2: Quang là T L2, K1 L5, K2 L1. Bản T L5 vòng 2 mới có trên nhánh feat/hung-r2-L5-T, chưa ghi nhận Quang đã kiểm.
5. Hồ sơ toàn nhóm còn thiếu kết quả vòng 2, QC5, số Gold và bản trình bày cuối. Chưa thể kết luận bài nhóm đã đủ điều kiện nộp.

Không dùng bảng thay đổi CSV thay cho bằng chứng quan sát. Các phần còn trống không được tính là lỗi bằng 0 hoặc lượt kiểm đã hoàn thành.
