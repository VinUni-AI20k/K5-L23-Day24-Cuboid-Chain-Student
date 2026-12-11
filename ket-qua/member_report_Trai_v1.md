# Báo cáo cá nhân vòng 2 · Bùi Kim Trại

Cập nhật 11/12/2026. Vai chính: Script Engineer; nhóm đã chốt guideline v1 theo xác nhận trực tiếp của Trại. Báo cáo ghi riêng kết quả thật, hồ sơ có nguồn và các lượt còn cần kiểm. Không tuyên bố hoàn thành toàn bộ lab.

## Việc đã có bằng chứng

- T L3: đã làm trên task CVAT 53, lưu và xuất `r2_L3_T.csv`, 59 hộp/6 frame trong 50 m. Có bảng sửa 15 thuộc tính che khuất, 2 lớp, 2 hướng và bỏ 2 hộp ngoài 50 m; có ID map, provenance và chứng cứ camera/LiDAR cục bộ. Cổng mới theo v1 ở `qc_handoff/r2_L3_T_v1/`: 1 E3 giữ có lý do, 0 cờ thiếu giải trình. Bản gate v0 trước đó giữ làm lịch sử; không đổi nhãn khi đồng bộ v1.
- Main đã có `r2_L3_K1.csv` và `r2_L3_K2.csv`. Hương ghi K2 sao nguyên K1, đã kiểm một phần; các mục chưa kiểm không được xem là đã hoàn thành.
- K1 L1 (98 hộp, 97 trong 50 m) và K2 L2 (55 hộp, 53 trong 50 m): file có trên main. Nguồn xác nhận giữ nguyên do Quang chuyển lại; lượt cập nhật hồ sơ này không nhận là đã review trực quan mới. Cục bộ còn 19 và 6 cờ tương ứng ở trạng thái pending_review, chưa được đưa lên Git làm cổng đạt.
- Script Engineer: giữ 7 luật Conservative; đã chạy lại vòng 1 trên audit 67 dòng và đủ 10 T/K1, 729 lượt hộp; TP 23, FN có hộp 33, 161 cờ, recall 23/56 = 41,07%, precision tối thiểu 23/161 = 14,29%. Báo riêng 10 E5 và một E3 ngoài 50 m. Bộ 27 kiểm thử hiện có đạt.
- Đã chạy QC vòng 2 trên đủ 10 T/K1, 718 lượt hộp trong 50 m: 72 cờ. Audit vòng 2 còn trống nên các chỉ số chất lượng TP/FP/FN/Precision/Recall chưa xác định. Số cờ không phải số lỗi người kiểm xác nhận.

## Điểm yếu và cải thiện

Chỉ số đã chọn ở báo cáo v0: số hộp E8 do K1 ghi trên T L3 / số hộp T L3 trong 50 m. Vòng 1: **6/62 = 9,68%**; mục tiêu đề xuất giảm ít nhất một nửa, xuống **≤4,84%**. Không có mốc phê duyệt mục tiêu trước vòng 2 được bổ sung trong lượt này.

Mẫu số T vòng 2 hiện có là **59**, còn tử số E8 sau kiểm đầy đủ chưa có audit xác nhận. Tỷ lệ vòng 2, mức giảm và mức đạt đo được để **null**. Theo RUBRIC.md, thiếu số liệu so sánh được thì tỷ lệ đạt mục tiêu dùng tính điểm là **0**, không phải 0 lỗi hoặc tự chấm đã cải thiện. K1 đổi từ Hương ở vòng 1 sang Hùng ở vòng 2, cần ghi khi diễn giải.

Hành động đã thực hiện: xem camera và BEV/mặt bên, phân biệt điểm nền, ghi vật che khi bật thuộc tính; sửa hướng đầu từ camera vì PCA không phân biệt đảo 180°. Các ca cây/hàng rào và nhóm xe hai bánh L3 vẫn cần người kiểm xác nhận độc lập, đặc biệt khi audit vòng 1 từng tắt thuộc tính tại hai ca s03f25.

## Còn cần làm

1. Rà và sửa/giải trình 25 cờ còn mở ở hai lượt kiểm L1/L2; nếu sửa, Save trên đúng task rồi xuất lại snapshot, không sửa CSV để làm cổng đạt.
2. Hỗ trợ Hùng/Hương kiểm hết các ca L3 chưa được kiểm; ghi audit chỉ cho lỗi thật được xác nhận. Lượt không thấy lỗi dùng ghi chú kết quả kiểm, không tạo dòng lỗi giả.
3. Khi Hùng có audit đầy đủ, Trại chạy lại kết quả nhóm và chỉ số E8 cá nhân cùng định nghĩa/phạm vi.
4. Bàn giao số liệu/giới hạn cho Hùng ghép báo cáo và slide, tham gia QC5 theo Hương; làm exit ticket và nộp link fork theo lớp.

Nguồn chi tiết: `script_report.md`, `script_eval_r2.json`, `qc_group_status_r2.json`, `r2_L3_T_handoff.md`, `r2_L3_K2_handoff.md`. Việc còn lại và vai phụ trách: `kiem-tra-hoan-thanh-Trai.md`.
