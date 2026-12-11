# Bàn giao audit cá nhân vòng 2 của Quang

Ngày bàn giao: 11/12/2026. Guideline dùng chung: v1.

## File gửi Hùng

`audit_log_r2_Quang.csv` có đủ 14 cột theo mẫu, hiện có 0 dòng lỗi đã xác nhận. Các cờ chưa phân xử được theo dõi riêng dưới đây. Số lỗi thực tế chưa xác định; việc kiểm trực quan toàn bộ hộp chưa có đầy đủ bằng chứng trong hồ sơ.

| Lượt | Đầu vào | Bản bàn giao | Kết quả và phạm vi kiểm |
| --- | --- | --- | --- |
| K1 L5, lượt 2 | r2_L5_T.csv, Hùng | r2_L5_K1.csv, 68 hộp | Giữ nguyên. Đã chạy QC và đối chiếu camera/LiDAR cho hai cờ E2/E3 tại s05f05 #3266. Chưa đủ căn cứ sửa hình học. |
| K2 L1, lượt 3 | r2_L1_K1.csv, Trại | r2_L1_K2.csv, 98 hộp | Quang giữ nguyên K1. Nguồn xác nhận K1 của Trại do Quang cung cấp; chưa có bằng chứng kiểm trực quan độc lập toàn bộ hộp hoặc phát hiện mới. |

## Các ca đang theo dõi

- **E2/E3, L5 s05f05 #3266:** giữ hình học do chưa xác định được mặt đường và biên vật trong vùng cây che. Giải trình từng cờ tại `qc_handoff/r2_L5_K1/r2_L5_K1_resolutions.csv`. Cổng K1 là `ready_to_handoff` với hai cờ giữ có lý do.
- **Ứng viên E8, cùng hộp:** cần xác minh liên hệ hộp với xe bị che trên camera. Thuộc tính giữ nguyên, chưa ghi thành lỗi audit.
- **L5 K2:** main d0d60c0 đã có `r2_L5_K2.csv`, 68 hộp. Dũng ghi nhận giữ nguyên; hồ sơ chưa có xác minh trực quan độc lập để phân xử hai cờ.

Chi tiết quan sát tại `quang_L5_r2_review.md` và `quang_L5_r2_qc_review.csv`.

## Số liệu bàn giao

Hùng tổng hợp 0 dòng lỗi đã xác nhận của Quang, kèm các ca còn mở nêu trên. Khi xác nhận được lỗi, bổ sung đúng người kiểm, lượt, mã lỗi, mức, nguồn và bằng chứng.

Precision, recall và tỷ lệ lỗi vòng 2 chưa đủ số liệu để tính. Tỷ lệ đạt mục tiêu cải thiện áp dụng theo RUBRIC.md và báo cáo cá nhân.
