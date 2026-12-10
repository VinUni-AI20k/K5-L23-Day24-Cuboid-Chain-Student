# Báo cáo Quang vòng 2

## File bàn giao

| Vai của Quang | Snapshot | Số hộp | Căn cứ |
| --- | --- | ---: | --- |
| T L2 | snapshots/r2_L2_T.csv | 55 | Bản K2 vòng 1 của Hương, giữ nguyên nhãn |
| K1 L5 | snapshots/r2_L5_K1.csv | 68 | T vòng 2 của Hùng tại 547d4d6; giữ hình học và kèm giải thích cờ QC |
| K2 L1 | snapshots/r2_L1_K2.csv | 98 | Giữ nguyên K1 theo yêu cầu Quang; xác nhận Trại giữ nguyên K1 được Quang chuyển lại |

L2 có đủ T/K1/K2, mỗi bản 55 hộp. Theo xác nhận Quang chuyển lại, Hương kiểm K1 và Trại kiểm K2 giữ nguyên kết quả. Nguồn xác nhận lưu trong `quang_round2_readiness.json`. Không có thời điểm kiểm được cung cấp. L1 K1/K2 cùng 98 hộp có nguồn ban đầu từ bản cuối vòng 1; việc dùng lại K1 được ghi theo xác nhận Trại do Quang chuyển lại.

## Audit L2 và guideline

Audit vòng 1 hiện có 67 dòng. L2 K1 không có dòng lỗi, phù hợp biên bản Trại không phát hiện lỗi. L2 K2 có 9 E5 của Hương: 3 nặng, 6 chính, đều ghi đã sửa. Chín ca khớp 9 hộp bổ sung từ 46 hộp K1 lên 55 hộp K2. Bảng nối 46 cặp cùng hình học nhưng khác ID và 9 hộp bổ sung nằm trong `snapshots/doi-chieu/`.

Nhóm thống nhất dùng **guideline v1** theo xác nhận Quang. Hồ sơ gồm `guideline_v0.md`, `cr_form.csv` với 3 đề xuất, `guideline_v1.md` có changelog và `guideline_confirmation_Quang.md` ghi dấu phiên bản. Ba thay đổi tập trung vào xác minh vật ma trước khi xóa, bằng chứng che khuất và ghi số đo đáy/chiều cao trước–sau. Phân tích audit nằm trong `danh-gia-guideline-Quang.md`.

## QC L5 trước khi bàn giao

Đã chạy công cụ QC của nhóm trên đúng `r2_L5_K1.csv`, dữ liệu LiDAR 6 frame, profile conservative, phạm vi 50 m và guideline v1. Có **2 cờ E2/E3 trên s05f05 #3266**, trong 68 hộp.

Đã xem vùng chiếu cam05/cam06 và điểm LiDAR lân cận. Cây che và xe phía sau khiến chưa đủ căn cứ xác định mặt đường và biên vật. Giữ hình học với lý do riêng cho từng cờ, bàn giao Dũng K2 phân xử. Ứng viên E8 chưa xác nhận nên chưa đổi thuộc tính hoặc thêm lỗi audit.

Kết quả cổng: `ready_to_handoff`, 2 cờ giữ có lý do, 0 cờ thiếu cách xử lý. Trạng thái này xác nhận hồ sơ cờ đã đủ để bàn giao. Chưa phải kết luận mọi hộp đúng hoặc đã nghiệm thu.

File đối chiếu: `qc_handoff/r2_L5_K1/r2_L5_K1_gate.json`, bảng flags/resolutions cùng thư mục và `quang_L5_r2_review.md`. Lần xem cờ không thay cho kiểm trực quan toàn bộ 68 hộp.

## Điểm yếu và số đo cải thiện

Vòng 1, K2 ghi thêm 8 ca E8 sau Quang K1 L1: **8/97 = 8,25%** trong 50 m. Mục tiêu đề xuất là giảm một nửa tỷ lệ, xuống khoảng 4,12%. Hành động là đối chiếu camera khi xác định che khuất, kiểm cả trường hợp bật/tắt sai và lưu bằng chứng trước khi chuyền. Chưa có mốc chốt trước vòng 2 được cung cấp cho mục tiêu đề xuất này.

Chưa có audit K2 L5 vòng 2 tương ứng để đo lại cùng chỉ số. Tỷ lệ lỗi E8 vòng 2, precision, recall và mức cải thiện đo được để `null`. Theo mục “Cách tính 7 điểm cải thiện” trong `RUBRIC.md`, trường hợp thiếu số liệu so sánh được có **tỷ lệ đạt mục tiêu bằng 0**. Đây là cách tính rubric, không phải kết luận vòng 2 có 0 lỗi.

Số QC tự động bổ sung: K1 L1 vòng 1 có 26 cờ/97 hộp (26,80 cờ/100 hộp); K1 L5 vòng 2 có 2 cờ/68 hộp (2,94 cờ/100 hộp). Hai lượt khác phần việc và đây là cờ theo luật, không phải số lỗi người kiểm xác nhận. Không dùng hai số này thay chỉ số E8 hoặc kết luận đạt mục tiêu.

## Phạm vi hoàn thành

Đã chuẩn bị đủ snapshot cá nhân, audit riêng 14 dòng, hồ sơ guideline và báo cáo bàn giao. Có `snapshots/r0_L2.csv` do Quang cung cấp; thông tin nguồn giữ tại `r0_L2_status.md`. Dũng K2 tiếp nhận hai cờ L5 còn cần phân xử. QC5, Gold, số đo audit vòng 2 và trình bày cuối cần hồ sơ chung của nhóm.
