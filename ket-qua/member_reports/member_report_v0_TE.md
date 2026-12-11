# Member report v0 · TE (hung096849)

Ghi trước vòng 2. Số liệu lấy từ snapshot và audit đã nộp, không lấy từ gold.

## Điểm yếu vòng 1 (từ audit K1 của TA trên L5)

TA ghi 24 dòng lỗi trên `r1_L5_T.csv` (89 cuboid). **E2 (đáy lệch mặt đường) chiếm 16/24 dòng (67%)** và 4/5 lỗi mức nặng. 10/16 dòng E2 có nguồn `PL` (pre-label tôi giữ nguyên mà không hạ đáy), 6/16 nguồn `T`.

| Mã | Số dòng | Mức nặng |
| --- | ---: | ---: |
| E2 đáy | 16 | 4 |
| E4 lớp | 3 | 0 |
| E3 kích thước | 2 | 0 |
| E5, E6, E8 | 1 mỗi mã | 1 (E2 đi kèm E4/E8 ở s01f45 1742) |

`checks.py` (luật R_DAY) trên cùng snapshot cũng gắn **16 cờ E2 trên 87 cuboid trong 50 m**.

## Chỉ số cá nhân (chốt trước vòng 2)

**Số cờ E2 của `checks.py` trên snapshot tác giả của tôi (`r<n>_L5_T.csv`), tính trên 10 cuboid trong 50 m: vòng 1 = 16/87 = 1,84; mục tiêu vòng 2 ≤ 0,60 (khoảng ≤ 5/87).**

Cách đo: `python ket-qua/checks.py ket-qua/snapshots/r2_L5_T.csv --data-vf <Data-VF>`, đếm cờ `ma_loi = E2`, chia cho `cuboid` in ra, nhân 10. Cùng phần việc L5, cùng 6 frame, cùng luật R_DAY (ngưỡng 0,3 m) ở hai vòng. Nếu guideline v1 đổi ngưỡng R-DAY-1, vẫn đo bằng ngưỡng 0,3 m của `checks.py` vòng 1 để so được, và ghi thêm số theo ngưỡng mới.

## Việc đã làm

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L5 | T | `r0_L5.csv` 133 pre-label → `r1_L5_T.csv` 89 cuboid (giữ 71, sửa 10, xóa 52, thêm 8); tiết kiệm 67,9% so với vẽ từ đầu; task 22 |
| L4 | K1 | `r1_L4_K1.csv` 88 cuboid từ 119 (xóa 31 hộp E6, sửa 1 hộp E2/E3); 33 dòng audit; task 23 |
| Trình bày | — | khung `gold_report.md`, `present_outline.md` |

## Thay đổi sẽ thử ở vòng 2

- Trước khi lưu, chạy `checks.py` trên bản đang sửa và xử lý hết cờ E2: hạ cả hộp ở view Side đến hàng điểm nền, không giữ nguyên đáy của pre-label.
- Kiểm từng hộp pre-label ở view Side, không chỉ ở Top, vì 10/16 lỗi E2 là hộp pre-label tôi đã giữ mà không kiểm đáy.
