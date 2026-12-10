# Quang kiểm tra bản L5 vòng 2

## Bản đầu vào và bàn giao

- Nguồn: `r2_L5_T.csv` của Hùng, commit 547d4d6, đã được gộp vào main 1c54f25.
- 68 hộp trên 6 frame; khác bản cuối vòng 1 75 hộp. Đã dùng đúng bản mới để chuẩn bị `r2_L5_K1.csv`.
- K1 đang giữ nguyên T. Không có sửa nhãn được xác minh trong lần đối chiếu này; không suy điều đó thành kết luận không còn lỗi.

## Kiểm bằng script và xem cờ

Chạy `checks.py` của nhóm với profile mặc định conservative trên đúng T vòng 2 và BIN của 6 frame L5. Kết quả: 68 hộp trong 50 m, 2 cờ trên cùng hộp `s05f05 #3266`: E2 và E3.

Đã xem vùng chiếu hộp trên cam05/cam06 bằng calibration của sequence_05 và đọc các điểm LiDAR lân cận. Camera cho thấy vùng cây che và xe phía sau trong hướng chiếu; chưa đủ căn cứ xác định mặt đường dưới vật hoặc sửa hình học. Hai cờ được giữ chờ phân xử, không kết luận báo nhầm hay lỗi thật. Có thêm ứng viên E8 cần xác minh liên hệ giữa hộp và xe bị che; chưa đổi thuộc tính.

Chi tiết ở `quang_L5_r2_qc_review.csv`. Các ảnh đối chiếu và phép tính giữ trong `local/L5_r2_evidence/`; không đưa dữ liệu camera/BEV lên Git. Cờ script gốc ở `local/quang_L5_r2_flags.csv`.

## Cổng bàn giao

File `r2_L5_K1.csv` đã có trên nhánh quang và trùng bản T mới. Bàn giao kèm hai cờ còn giữ và lý do chưa sửa; nhờ Dũng/K2 phân xử hộp #3266 trên CVAT, không ghi tất cả cờ đã sạch.

Lần xem cờ này không thay cho kiểm trực quan toàn bộ 68 hộp. Chưa có audit đủ để tính precision/recall riêng vòng 2 hay mức cải thiện cá nhân.

Cổng bàn giao đã chạy trên đúng K1 với guideline v1: `qc_handoff/r2_L5_K1/r2_L5_K1_gate.json`. Trạng thái `ready_to_handoff`, 2 cờ giữ có lý do và 0 cờ thiếu cách xử lý. Hai ca vẫn cần Dũng/K2 phân xử, không coi là đã sửa hoặc báo nhầm.
