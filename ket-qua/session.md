# Phiên làm việc · Day 24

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
