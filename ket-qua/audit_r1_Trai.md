# Bàn giao audit cá nhân vòng 1 · Trại

File Hùng lấy để tổng hợp: **audit_r1_Trai.csv**.

| Lượt kiểm của Trại | Kết quả | Bằng chứng bàn giao |
| --- | --- | --- |
| K1 kiểm Quang/L2 | Trại xác nhận đã kiểm đủ 6 frame, chưa phát hiện lỗi; giữ nguyên nhãn | snapshots/r1_L2_K1.csv, 46 hộp, cùng dữ liệu với bản T |
| K2 kiểm Dũng/L1 | 8 E8 mức nhẹ, đã bật occluded | snapshots/r1_L1_K1.csv và snapshots/r1_L1_K2.csv |

CSV chỉ gồm lỗi do Trại phát hiện: round=1, lat=L1, tac_gia=Dung, nguoi_kiem=Trai, luot=3. Các khóa frame/ID đã đối chiếu với K1/K2: occluded từ 0 thành 1. Thuộc tính 0 giữ nguyên từ r0 và T đến K1 nên các dòng ghi nguồn PL. Đây là các ca Trại đã xác nhận trước đó, không phải kết quả kiểm mới của AI.

Không thêm dòng lỗi cho Quang/L2 vì chưa phát hiện lỗi. CSV này không chứa lỗi Hương hoặc Hùng tìm thấy trên L3, cũng không chứa các dòng Quang kiểm Dũng.

## Để Hùng tổng hợp

- Lấy audit_r1_Trai.csv làm đầu vào cá nhân của Trại, ghép cùng audit của các thành viên.
- Không ghép thêm bảng measurement_inputs/r1/audit_log_r1_trial.csv: đó là bảng tạm từng dùng đo thử, có các dòng đã nằm trong những file cá nhân.
- Sau khi audit chung đã được Hùng chốt và đẩy lên Git, Trại lấy đúng file chung về, chạy script_eval.py trên T/K1 rồi cập nhật report.
- File hiện tại là vòng 1. Audit vòng 2 chỉ được bổ sung từ các lượt kiểm và snapshot thực tế, không suy từ trạng thái trên bảng tiến độ.

Nếu bổ sung một ca khác, cần có đúng frame/ID, mã lỗi, mức, bằng chứng và trạng thái sửa. Không tự thêm E3 cho nhận xét gương xe khi chưa đủ đối chiếu.

## Sau tổng hợp

Hùng đã ghép đủ 8 dòng cá nhân Trại vào audit chính thức 58 dòng (commit 166c74c, PR #14). Trại đã lấy bản main a7740c4 và chạy lại QC: 23/56 lỗi gắn được cuboid khớp, 161 cờ. Kết quả và phạm vi đo nằm trong `script_report.md`.
