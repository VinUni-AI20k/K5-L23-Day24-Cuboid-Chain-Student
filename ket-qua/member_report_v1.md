# Báo cáo kết quả v1 · 999DoaHong

Giữ 24 frame, 4 tác giả và cùng 90 hộp đo được nền trong cả hai vòng. Đảo K1/K2 theo lịch. Cả hai lượt tính E2 ở bản K2 bằng độ lệch đáy >0,30 m. Đây là số đo từ quy trình LiDAR mô phỏng.

| Thành viên / phần | E2 sau K2 vòng 1 | Mục tiêu | E2 sau K2 vòng 2 | Tỷ lệ đạt mục tiêu trong mô phỏng |
| --- | ---: | ---: | ---: | ---: |
| T1 / L1 | 0/21 | Giữ 0/21 | 0/21 | 0% do cơ sở bằng mục tiêu. 6 cờ E6 chờ camera. |
| T2 / L2 | 1/24 | 0/24 | 1/24 | 0%. #6070 còn chờ kiểm Side. |
| T3 / L3 | 4/26 | ≤2/26 | 1/26 | 100%. Kết quả giảm 3 trên mức cần giảm 2, giới hạn ở 100%. |
| T4 / L4 | 0/19 | Giữ 0/19 | 0/19 | 0% do cơ sở bằng mục tiêu. Ngoài phép đo E2, đã xác minh 2 ca E5 nặng ở L4. |

Phép tính minh họa theo rubric cho mục cải thiện là 7 × (0 + 0 + 1 + 0) / 4 = 1,75 trên 7. Chỉ số này dùng kết quả mô phỏng, chưa có chấm điểm của Coach.

1. L3 căn 2 hộp trong vòng 1 và thêm 3 hộp trong vòng 2. E2 trên phần đo được của L3 giảm từ 4/26 xuống 1/26 sau K2.
2. Cả nhóm giảm từ 5/90 xuống 2/90 trên cùng tập hộp có nền đo được. Hai ca phải mở Side là L2 s02f10 #6070 và L3 s01f47 #229.
3. Cổng script vẫn báo 137 cờ ở bản K2 vòng 2, kể cả khi đã sửa 3 hộp trong vòng. Cần xem lại phạm vi lấy mẫu nền của R_DAY. Trong 231 ứng viên E5 của lượt tự động, đã xác minh 1 ca và loại 3 ca. Lượt xem camera còn phát hiện 1 ca ngoài tập ứng viên. Xem [quyết định QC5](decision.md).

Số hộp có tâm trong 30 m chuyển từ 514 ở r0 xuống 352 ở v1. Theo phần việc, L1 74 → 68, L2 126 → 80, L3 168 → 169 và L4 146 → 35. Hiệu suất cuboid/giờ chờ số phút gán và kiểm thực tế trên CVAT.
