# Thông tin phiên thực hành Day 24

## Thông tin chung

- Nhóm: 01
- Ngày thực hiện: 10/12/2026
- Trưởng nhóm: Nguyễn Tấn Dũng
- Mã sinh viên: 2A202603031
- Số thành viên: 5
- Nguồn dữ liệu: Data-VF
- Tổng số frame: 30
- Số frame mỗi lát: 6
- SEED: Chưa xác nhận

## Danh sách frame

- Phương pháp lấy mẫu: Lấy cách đều trên 5 sequence.
- Danh sách frame: frames/frames.txt
- SHA256: 8ded3676e855b847001545205b205eb5ab9c10e0bdc6a369200ee16f19e12e29

## Lịch phân công

- Vòng 1: schedule.csv
- Vòng 2: schedule_r2.csv

## Cấu hình pre-label L1

- Mô hình: PointPillars
- Trọng số: epoch_160.pth
- score_thr: 0.3
- min_points: 10

## Quy trình thực hiện

- Vòng 1: Annotation, K1, K2 theo guideline v0.
- Vòng 2: Áp dụng guideline v1 và cổng kiểm tra QC.
- Nghiệm thu: QC5 và đối chiếu Gold theo yêu cầu bài lab.
