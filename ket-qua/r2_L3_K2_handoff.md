# L3 vòng 2 · Lượt K2 của Hương: giữ nguyên bản K1, kiểm một phần

Người kiểm: Hương. Ngày: 2026-12-10. Gate: **ready_to_handoff** (mã thoát 0).

## Nguồn gốc `snapshots/r2_L3_K2.csv` (ghi rõ để đối chiếu)

- **K2 là bản sao nguyên trạng của `r2_L3_K1.csv`**, không xuất từ CVAT. Lượt K2 không sửa hộp nào.
- sha256 K1 = K2 = `0f06e26abf9fdb203abaee969a209a04873eb24e192eb60f4848d6bfffb24e08`. 59 hộp, 6 frame.
- Lý do không xuất từ CVAT: task L3 duy nhất trên máy Hương là **task 46** (`D14-DAY24-NGUYENTANDUNG-L3-A`), nhưng task này vẫn chứa bản vòng 1: 63 hộp, ID 5015–5078, trùng hình học 59/61 hộp với `r1_L3_K2.csv`, chỉ 40/59 với `r2_L3_K1.csv`. Xuất task 46 sẽ làm mất 19 thay đổi của Trại và bản K1 của Hùng. Task chứa bản K1 (khả năng là task 53 trên máy Trại) không có trên máy này.

## Gate K2

- `qc_handoff/r2_L3_K2/`, guideline v0 (sha `bc8553a7…`, cùng bản với gate L4 T), profile conservative, 50 m, qc_run `ca86c535…`.
- 1 cờ: **s03f35 #5464 E3/R_SIZE → giữ**. Hương xác nhận: kích thước hộp khớp cụm điểm trong dung sai ±10% (Pedestrian); h=1,43 do người bị xe che một phần.

## Đã kiểm (theo Hương, giữ nguyên)

| ID | Frame | Nghi vấn từ số liệu | Kết quả |
|---|---|---|---|
| 5429 | s03f05 | K1 hạ đáy 0,33 m (−1,61 → −1,94) | Giữ |
| 5485 | s03f55 | Đáy Bus −2,19, thấp hơn xe khác ~0,5 m | Giữ |
| 5458 | s03f25 | Đáy −1,28, cao hơn xe bên cạnh ~0,4 m | Giữ |
| 5464 | s03f35 | Cờ E3 của script | Giữ (lý do ở trên) |

Không có lỗi xác minh nên không có dòng audit `luot=3` mới. Chưa xác định 4 hộp trên được mở trên task CVAT nào.

## Chưa kiểm (giới hạn của lượt K2 này)

1. #5453 (s03f15, Cyclist): l=0,46, w=1,28, nghi đảo l/w hoặc sai yaw.
2. 19 thay đổi của Trại (`r2_L3_T_changes.csv`): 2 Car→Truck, 2 đảo yaw, 15 bật occluded.
3. Nhất quán: #5432 (van giữ Car) so với 5431/5444; #5434 Truck dài 2,86 m; nhóm xe hai bánh s03f15.
4. Rà toàn bộ frame tìm E5/E6, nhất là s03f25 và s03f35 (5 hộp mỗi frame).

Các mục này để QC5 lấy mẫu và quét frame; không được coi là đã kiểm.
