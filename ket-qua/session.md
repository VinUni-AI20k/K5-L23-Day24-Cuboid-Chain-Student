# Phiên làm việc · Day 24

## Lượt dựng lại trong workspace

Các tệp có dấu `mo_phong_lidar` được tạo ngoại tuyến từ bản tác giả vòng 1 và các điểm LiDAR Data-VF. Mã vai trong audit đi theo lịch mô phỏng. Các vòng review trực tiếp của thành viên, xác nhận camera và kết quả Gold của Coach được ghi riêng khi có dữ liệu.

Tái tạo snapshot và số đo mô phỏng bằng `python scripts/replay_day24.py --data-vf Data-VF --out-dir local/replay`. Giữ các phát hiện từ camera và LiDAR trong [nhật ký QC5](qc5-frames.csv). Kiểm cấu trúc bằng `python -m labkit --checkpoint submit`. Bản PDF trình bày kết quả mô phỏng và quyết định Rework cho bộ snapshot đó.

- Thành viên theo thứ tự luân phiên: T1 (Phong), T2 (Núi), T3 (Trường), T4 (Long)
- Seed nhóm dùng để bốc frame từ dữ liệu cục bộ: `24`
- Nguồn: `Data-VF` (BIN đã sắp xếp theo tên trong từng sequence)
- SHA256 danh sách frame: `774a1cc8f5d0f76d7b24eb95ee8d4599690788ccd88cac2b6735ff19a21e0fc4`

## Các đoạn đã chọn và lịch vòng 1

| Phần việc | Frame | T | K1 | K2 |
| --- | --- | --- | --- | --- |
| L1 | `s04f12`–`s04f17` | T1 | T2 | T3 |
| L2 | `s02f10`–`s02f15` | T2 | T3 | T4 |
| L3 | `s01f42`–`s01f47` | T3 | T4 | T1 |
| L4 | `s03f43`–`s03f48` | T4 | T1 | T2 |

[Lịch vòng 2](schedule_r2.csv) giữ tác giả và frame, đồng thời đổi K1 và K2 trong từng phần việc.

Đối chiếu `local/frame_manifest.csv` với task CVAT và xác nhận phân công trước khi bắt đầu gán nhãn.

## Tiến độ T1 · L1

- CVAT local: task 107 `DAY24-999DOAHONG-L1`, sáu frame `s04f12`–`s04f17`.
- Snapshot gốc `snapshots/r0_L1.csv`: 148 cuboid. Snapshot T tạm để nhóm rà `snapshots/r1_L1_T.csv`: 142 cuboid.
- T đã loại sáu hộp trên xe gắn LiDAR, sửa hai lớp thành `Cyclist`, căn đáy 29 hộp theo mặt đường ở Side. Starter QC còn sáu cờ điểm thưa E6; chi tiết các ca cần rà có trong [ghi chú L1 vòng 1](review_L1_r1_T.md); ảnh gốc vẫn ở local của Phong.
- Trước bàn giao K1 cần xác nhận sáu ca điểm thưa, rà vật thiếu và chốt guideline v0 với nhóm.

## Snapshot tác giả vòng 1 đã nhận

Các CSV T của cả bốn phần việc hiện có trong `snapshots/`. Đây mới là bàn giao từ tác giả; chưa có lượt K1/K2 hoặc audit vòng 1 nên chưa thể khóa bộ nhãn v0.

| Phần việc | Tác giả | r0 | r1 T | Số hộp T | Trạng thái tiếp theo |
| --- | --- | --- | --- | ---: | --- |
| L1 | T1 · Phong | `r0_L1.csv` | `r1_L1_T.csv` | 142 | Xác nhận 6 cờ E6, rà vật thiếu, rồi K1 |
| L2 | T2 · Núi | `r0_L2.csv` | `r1_L2_T.csv` | 109 | K1 · T3 |
| L3 | T3 · Trường | `r0_L3.csv` | `r1_L3_T.csv` | 251 | K1 · T4 |
| L4 | T4 · Long | `r0_L4.csv` | `r1_L4_T.csv` | 37 | K1 · T1; ưu tiên rà 196 hộp đã xóa |

Kết quả đối chiếu số lượng, chi phí sửa và giới hạn hiện tại nằm trong [bảng tiến độ vòng 1](progress.md). Các cờ QC tự động là gợi ý để mở đúng frame/ID trên CVAT, không thay thế lượt kiểm chéo.
