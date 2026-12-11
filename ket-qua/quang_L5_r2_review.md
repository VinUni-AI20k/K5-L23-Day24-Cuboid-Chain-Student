# Kiểm tra L5 vòng 2 của Quang

## Đầu vào

`r2_L5_T.csv` của Hùng tại commit 547d4d6, 68 hộp trên 6 frame. Bản bàn giao K1 là `r2_L5_K1.csv`, giữ nguyên hình học và thuộc tính.

## Kết quả QC

Chạy `checks.py` với profile conservative, dữ liệu BIN của 6 frame L5 và phạm vi 50 m. Kết quả: 68 hộp, hai cờ E2/E3 trên `s05f05 #3266`.

Đã đối chiếu vùng chiếu hộp trên cam05/cam06 theo calibration sequence_05 và các điểm LiDAR lân cận. Vùng cây che và xe phía sau khiến chưa xác định được mặt đường dưới vật và biên vật. Giữ hình học, chờ phân xử E2/E3. Ứng viên E8 cần xác minh liên hệ hộp với xe bị che; thuộc tính occluded giữ nguyên.

Chi tiết từng ca tại `quang_L5_r2_qc_review.csv`. Ảnh và phép tính đối chiếu lưu tại `local/L5_r2_evidence/`.

## Bàn giao

Cổng QC trên K1 với guideline v1: `qc_handoff/r2_L5_K1/r2_L5_K1_gate.json`. Trạng thái `ready_to_handoff`, hai cờ giữ có lý do và 0 cờ thiếu cách xử lý. Dũng K2 tiếp nhận phân xử hộp #3266.

Phạm vi đối chiếu trực quan của hồ sơ này là các cờ trên #3266, chưa bao gồm toàn bộ 68 hộp. Số liệu audit vòng 2 chưa đủ để tính precision, recall và mức cải thiện cá nhân.
