# Báo cáo cá nhân vòng 1 · Trại

Trạng thái: số liệu vòng 1 đã có; mục tiêu vòng 2 là đề xuất; nhóm xác nhận giữ nguyên guideline vòng 1 và phạm vi 50 m. Báo cáo này là phần cá nhân gửi Hùng ghép báo cáo thành viên của nhóm.

## Việc đã tham gia

- Tác giả L3: xuất r0 và bản tác giả vòng 1; phần việc đã qua Hương kiểm K1 và Hùng kiểm K2.
- K1 kiểm Quang/L2: theo xác nhận của Trại, chưa phát hiện lỗi, giữ nguyên nhãn và bàn giao snapshot 46 hộp. Không thêm dòng lỗi giả vào audit.
- K2 kiểm Dũng/L1: audit ghi 8 E8 đã sửa; đối chiếu K1/K2 cho thấy 8 lần occluded từ 0 sang 1.
- Phụ trách đo QC: bàn giao audit cá nhân cho Hùng tổng hợp, lấy audit chính thức cập nhật 67 dòng trên main qua PR #20, ghi nguồn và đo đủ 10 snapshot T/K1 bằng bản 7 luật main. Kết quả vòng 1 trên 56 lỗi gắn được cuboid: 23 lỗi khớp, 161 cờ; recall 41,07%, precision tối thiểu 14,29%. Một E3 ngoài 50 m và 10 E5 chưa có cuboid được báo riêng. Chi tiết lựa chọn đúng bản L2 K1 và mẫu số xem script_report.md.

## Điểm yếu và chỉ số so sánh

Chọn chỉ số: **tỷ lệ hộp có lỗi E8 được K1 ghi trên snapshot tác giả L3**. Đếm mỗi khóa frame/ID một lần, chia số hộp tác giả trong cùng phạm vi. Chỉ số này đo lỗi quan sát trên bản tác giả, bao gồm cả lỗi pre-label còn sót; không tự quy cả 6 lỗi thành lỗi tác giả tạo ra.

Theo audit Hương, L3 có 6 E8: 4 dòng nguồn T và 2 dòng PL. Cần rà cả bật occluded sai và tắt sai, không chỉ nhìn các cờ script gợi ý bật.

| Phạm vi ngang | Hộp L3 T | Hộp E8 | Tỷ lệ vòng 1 | Mục tiêu đề xuất giảm ≥50% |
| --- | ---: | ---: | ---: | ---: |
| ≤50 m | 62 | 6 | 9,68% | ≤4,84% |
| ≤30 m | 45 | 5 | 11,11% | ≤5,56% |

Dùng hàng 50 m vì nhóm giữ nguyên guideline. Hàng 30 m chỉ để tham khảo, không phải phạm vi đang áp dụng. Giữ cùng định nghĩa và phạm vi khi đo vòng 2; không so trực tiếp 50 m vòng 1 với 30 m vòng 2. Mẫu số vòng 2 lấy từ chính bản r2_L3_T trong phạm vi đó, ghi cả tử số/mẫu số. Hùng là K1 L3 vòng 2 thay Hương; ghi rõ thay đổi người kiểm khi diễn giải kết quả.

## Sáu ca E8 làm bằng chứng

| Frame | ID trên L3 T | Nguồn audit | Thao tác K1 ghi |
| --- | --- | --- | --- |
| s03f05 | 5176 | T | Bật occluded |
| s03f15 | 5188 | PL | Bật occluded |
| s03f15 | 5191 | PL | Bật occluded; ca này ngoài 30 m |
| s03f25 | 5208 | T | Tắt occluded |
| s03f25 | 5224 | T | Tắt occluded |
| s03f45 | 5283 | T | Bật occluded |

## Hành động cho vòng 2

1. Bắt đầu từ L3 đã qua K2 vòng 1 và đối chiếu đúng task/frame; dùng nguyên guideline vòng 1 theo xác nhận của nhóm.
2. Rà từng hộp bằng camera và LiDAR: tìm vật che phía trước, kiểm trường hợp thuộc tính đang bật sai và tắt sai, kiểm phần thân/gương trong hộp.
3. Save và xuất r2_L3_T.csv, chạy cổng QC, kiểm các cờ hoặc ghi lý do giữ lại. Cờ không khớp audit vẫn cần xác minh.
4. Bàn giao cho Hùng kiểm K1 rồi Hương kiểm K2. Gom audit thật để đo lại chỉ số trên bản T.
5. Tính mức đạt mục tiêu theo rubric, giới hạn 0–1; chưa có dữ liệu vòng 2 thì để trống/null, không ghi đã giảm lỗi.

Chưa có số liệu cải thiện vòng 2. Kết quả review Quang không phát hiện lỗi được ghi cho vòng 1; không dùng nó thay bằng chứng lượt K2 vòng 2.

Cập nhật 11/12: vòng 2 đã được nhóm chốt dùng guideline v1 theo xác nhận trực tiếp của Trại. Mốc v0 và mục tiêu ở trên giữ để đối chiếu; trạng thái mới xem `member_report_Trai_v1.md`.
