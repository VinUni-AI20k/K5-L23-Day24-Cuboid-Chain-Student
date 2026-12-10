# Báo cáo kết quả cải thiện v1 · Nhóm T12

- **Đầu mối tổng hợp:** `viewer1102`
- **Nguồn:** `audit_log_r1.csv` (120 dòng; 120/120 = 100,0% đủ mã lỗi, mức và bằng chứng) và `audit_log_r2.csv` (13 dòng; 13/13 = 100,0% đủ mã lỗi, mức, bằng chứng và cột `co_bi_script_co`).
- **Cơ sở so sánh thống nhất:** số lỗi nguồn tác giả (`nguon_loi = T`) trên 10 cuboid của cùng phần việc (`L1`–`L5`, giữ nguyên tác giả và 30 frame, đảo chỗ `K1 ↔ K2` theo `schedule_r2.csv`).

## Bảng so sánh kết quả cá nhân vòng 1 → vòng 2

| Thành viên | Phần việc | Lỗi r1 (hộp `_T`) | Chỉ số r1 (/10 hộp) | Mục tiêu r2 | Lỗi r2 (hộp `_T`) | Chỉ số r2 (/10 hộp) | Tỷ lệ đạt mục tiêu |
| --- | :---: | --- | ---: | ---: | --- | ---: | ---: |
| `quangts2531` | L1 | 24 (82 hộp) | 2.93 | ≤ 1.46 | 2 (80 hộp) | 0.25 | 100.0% |
| `rifujin123` | L2 | 21 (68 hộp) | 3.09 | ≤ 1.54 | 4 (66 hộp) | 0.61 | 100.0% |
| `Derr` | L3 | 13 (57 hộp) | 2.28 | ≤ 1.14 | 3 (55 hộp) | 0.55 | 100.0% |
| `viewer1102` | L4 | 20 (93 hộp) | 2.15 | ≤ 1.08 | 3 (94 hộp) | 0.32 | 100.0% |
| `PDManh23` | L5 | 27 (93 hộp) | 2.90 | ≤ 1.45 | 1 (92 hộp) | 0.11 | 100.0% |

- **Tỷ lệ đạt mục tiêu trung bình nhóm:** **100,0%** → **Điểm cải thiện dự kiến (thang 7):** `7.00 / 7.00`.
- **So sánh vai kiểm K1 (sau khi đảo vai theo `schedule_r2.csv`):** tổng lỗi bỏ lọt sau K1 giảm từ **31 lỗi** (vòng 1) xuống **5 lỗi nhẹ** `E2` tinh chỉnh `0,21–0,29 m` theo `DX-01` (vòng 2); số lỗi do K1 gây thêm (`nguon_loi = K1`) giảm từ **1** (vòng 1: `L1 s01f08 #4437`) xuống **0** (vòng 2).

## Ba kết luận có số liệu sau vòng 2

1. **Áp dụng `guideline_v1.md` (`DX-01`–`DX-04`) và cổng QC `checks.py` làm giảm 87,6% tổng lỗi nguồn tác giả:** từ `105` lỗi trên `393` hộp (trung bình `2,67` lỗi/10 hộp ở vòng 1) xuống còn `13` lỗi trên `387` hộp (`0,34` lỗi/10 hộp ở vòng 2), trong đó cả 5/5 thành viên đều đạt 100% mục tiêu đã chốt trước vòng 2.
2. **Lỗi `E2` (sai đáy > 0,30 m) giảm từ 44 lỗi xuống 0 lỗi vượt ngưỡng 0,30 m:** ở vòng 2, cổng `R_DAY` không còn bất kỳ cờ nào (`co = 0`); 5 dòng `E2` mức nhẹ ở lượt K2 vòng 2 đều là tinh chỉnh sâu trong khoảng `0,21–0,29 m` đưa về sát `≤ 0,20 m` theo `DX-01`.
3. **Cổng QC vòng 2 và đảo vai K1/K2 giúp chặn lỗi an toàn nghiêm trọng trước QC 5:** `R_OPPOSING_FLOW` gắn cờ và K1 (`viewer1102`, mới đảo từ K2 sang K1 của L2) bắt ngay ca xe buýt ngược đầu 180° (`L2 s05f41 #4831`, `co_bi_script_co = co`); chênh lệch số hộp `_T` giữa hai vòng chỉ 1–2 hộp/phần (do xóa hộp ma `E6` và bổ sung `Bus`/`Truck` `E5` ở vòng 1) nên cơ sở so sánh trên 10 hộp vẫn giữ nguyên độ tin cậy.

## Lưu ý

Báo cáo ghi nhận chuyển biến kỹ thuật theo số liệu cùng đơn vị, không dùng để xếp hạng thành viên.
