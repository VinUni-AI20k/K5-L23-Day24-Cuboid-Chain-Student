# Báo cáo cá nhân vòng 1 · Quang

## Việc đã làm và file bàn giao

- Tác giả L2: gán thủ công 46 hộp/6 frame, xuất r1_L2_T.csv.
- K1 L1 của Dũng: T có 101 hộp, K1 có 98 hộp. Audit tổng hợp chính thức ghi 14 dòng do Quang kiểm: 5 E3, 4 E7, 3 E6, 1 E2 và 1 E1. Một hộp có thể có nhiều mã lỗi, nên không tính 14 dòng thành 14 hộp riêng.
- K2 L5 của Hùng: file r1_L5_K2.csv giữ nguyên 75 hộp của K1 theo yêu cầu người dùng, không thêm lỗi vào audit.
- Guideline owner: đã có guideline_v0.md, cr_form.csv gồm 3 đề xuất và guideline_v1.md có changelog; người xác nhận 3 đề xuất ghi Quang.

Audit cá nhân hiện lấy đúng 14 dòng người kiểm Quang từ audit_log_r1.csv của Hùng ở main a7740c4. Không còn dùng 21 thay đổi CSV làm danh sách lỗi. Bản đối chiếu cũ vẫn có trong lịch sử Git và local.

## Điểm cần cải thiện ở lượt kiểm

Sau lượt Quang kiểm K1 L1, Trại ghi thêm 8 ca E8 khi kiểm K2. Đối chiếu K1/K2 cho thấy thuộc tính occluded của các ca này từ 0 thành 1. Đây là các lỗi còn tồn sau K1 theo audit, không phải lỗi Quang tạo ra; nguồn PL được giữ như audit chính thức.

| Chỉ số | Vòng 1 | Mục tiêu đề xuất trước vòng 2 |
| --- | ---: | ---: |
| Hộp E8 được K2 ghi thêm / hộp K1 trong 50 m | 8/97 = 8.25% | Giảm ít nhất một nửa tỷ lệ, còn ≤4.12% |

Nếu mẫu số vẫn là 97 hộp thì tương đương không quá 4 hộp E8. Khi mẫu số đổi, tính bằng tỷ lệ, ghi đủ tử số/mẫu số; mục tiêu này là đề xuất để nhóm chốt trước khi đo vòng 2.

Vòng 2 Quang kiểm K1 L5 thay vì L1, K2 là Dũng thay vì Trại. Khác phần việc/người kiểm có thể ảnh hưởng kết quả; ghi rõ khi diễn giải mức cải thiện. Chưa có audit vòng 2 thì không tính điểm cải thiện hoặc coi số lỗi bằng 0.

## Hành động vòng 2

1. Rà từng hộp theo Top/Side/Front và camera; kiểm cả occluded đang bật sai lẫn tắt sai. Ghi vật che và góc quan sát.
2. Kiểm đầu/đuôi, mặt đường, đủ kích thước; chạy QC trước khi chuyền và ghi lý do cho cờ giữ lại.
3. Là T L2, K1 L5, K2 L1 theo schedule_r2.csv; chỉ xuất snapshot sau lượt thật.
4. Nhóm cần dùng cùng guideline. Ghi chú ban đầu từng có hai cách ghi v0/v1. Nhóm sau đó thống nhất dùng v1 theo xác nhận Quang; xem guideline_confirmation_Quang.md.

## K1/K2 của L2

Trại xác nhận K1 L2 gồm 46 hộp và chưa phát hiện lỗi. Đã phục hồi đúng bản được dẫn trong review_notes_r1.md: commit 9b5ec42d2a7736c20ac7120dcf8f112d65390606, SHA256 2279e4ee8743a7eab6c9f97d5d78aef0016e9348a90a6c990ef24d91b310cf76. Không dùng bản K2 55 hộp hoặc tệp gộp 101 hộp thay cho bằng chứng K1; bản trước khi sửa giữ ở local và trong lịch sử Git.

Đã nhận r1_L2_K2.csv từ Hương tại nhánh huong a852595: 55 hộp/6 frame. Có 46 cặp khớp hình học với K1 và 9 hộp bổ sung. Audit tổng hợp 67 dòng đã ghi 9 E5 do Hương phát hiện ở K2 (3 nặng, 6 chính), tất cả ghi đã sửa; frame/ID khớp bảng đối chiếu. Bản xuất phát vòng 2 đã cập nhật theo K2 mới nhận.
