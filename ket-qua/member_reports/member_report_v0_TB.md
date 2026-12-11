# Member report v0 · TB (plastma65)

Ghi trước vòng 2. Số liệu lấy từ snapshot và audit đã nộp, không lấy từ gold.

Vai vòng 1: tác giả L2 (task 47), K1 L1 (task 48), K2 L5 (task 51), đều trên máy TB. Vai chung: Sprint script (`checks.py`, `script_report.md`).

## Điểm yếu vòng 1 (từ audit K1 của TC trên L2 và K2 của TC trên L1)

**Lượt tác giả L2.** TC ghi 19 dòng trên `r1_L2_T.csv` (56 cuboid): 12 lỗi thật, tất cả mức chính, 7 dòng cờ nhầm hoặc chưa xử lý.

| Mã | Lỗi thật | Nguồn PL | Nguồn T |
| --- | ---: | ---: | ---: |
| E2 đáy | 8 | 6 | 2 |
| E7 lệch tâm | 3 | 0 | 3 |
| E6 hộp ma | 1 | 0 | 1 |

- **E2 chiếm 8/12 lỗi.** Cả 8 hộp lệch đáy 0,30–0,40 m (6 lún, 2 lơ lửng), đúng vùng cờ `R_DAY` mà tôi coi là sát ngưỡng nên giữ lại khi tự kiểm. 6/8 là hộp pre-label tôi giữ nguyên đáy.
- **E7:** 3 xe con lệch 0,67–1,32 m theo chiều dài. `checks.py` đã gắn cờ cả 3 nhưng tôi không xử lý.

**Lượt K1 L1.** Tôi sửa 7 lỗi (3 E3, 1 E2, 1 E4, 2 E5), nhưng bỏ qua 17 cờ E7 vì tỷ lệ điểm ngoài hộp chỉ 0,11–0,19. Ở K2, TC đo lại và dời 11 hộp lệch 0,33–1,43 m, cộng 1 hộp lún 0,30 m mà tôi cũng xếp vào cờ nhầm. Cờ E7 có tỷ lệ thấp vẫn có thể là xe lệch hơn 1 m.

**Thao tác CVAT.** Có 2 hộp vẽ bằng Track, 5 hộp nghiêng dưới 1° do kéo ở view Front/Side, nên phải xuất lại snapshot 3 lần.

## Chỉ số cá nhân (chốt trước vòng 2)

**Số cờ `checks.py` còn lại trên snapshot tác giả của tôi (`r<n>_L2_T.csv`), tính trên 10 cuboid trong 50 m. Vòng 1 là 18/56 = 3,2. Mục tiêu vòng 2 là ≤ 1,5 (khoảng ≤ 8/56).**

Cách đo:
```powershell
python ket-qua/checks.py ket-qua/snapshots/r2_L2_T.csv --data-vf <Data-VF>
```
Lấy `co` chia cho `cuboid` in ra, rồi nhân 10. Hai vòng dùng cùng phần việc L2, cùng 6 frame và cùng bản `checks.py` của vòng 1 (commit trên `main` trước vòng 2). Nếu vòng 2 đổi ngưỡng luật, tôi vẫn đo bằng bản vòng 1 để so được, và ghi thêm số theo luật mới.

Vòng 1 có 18 cờ: 10 E2 (`R_DAY`) và 8 E7 (`R_LECH`).

## Việc đã làm

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L2 | T | `r0_L2.csv` 63 pre-label (PointPillars Day 14) → `r1_L2_T.csv` 56 cuboid (giữ 40, sửa 7, xóa 16, thêm 9). Chi phí 17,3, tiết kiệm 69,1% so với vẽ từ đầu. Tự kiểm bằng `checks.py`: 25 → 18 cờ |
| L1 | K1 | `r1_L1_K1.csv` 102 cuboid, 7 dòng audit (3 E3, 1 E2, 1 E4, 2 E5), đối chiếu camera. `checks.py`: 23 → 19 cờ |
| L5 | K2 | `r1_L5_K2.csv` 92 cuboid, 3 dòng audit E5 mức nặng ở s04f24 (2 Cyclist xe máy khoảng 15 m và 19 m, 1 Pedestrian khoảng 24 m, cả T và K1 đều bỏ sót). Tìm bằng cách gom cụm điểm LiDAR ngoài hộp rồi chiếu lên camera, vì bản K1 có 0 cờ |
| Sprint script | — | `checks.py`: thêm 5 luật vào 3 luật mẫu, tổng 8 luật: `R_LOP` (E4), `R_LECH` (E7), `R_TRUC` và `R_NGUOC` (E1), `R_TRUNG` (E6). Ca tự tạo: 6/6 lỗi cố ý bị gắn cờ, 0 cờ trên 4 hộp đúng. Khung `script_report.md` |

## Thay đổi sẽ thử ở vòng 2

- Không bỏ cờ nào chỉ vì số đo nằm sát ngưỡng. Mọi cờ E2 phải mở view Side và hạ hoặc nâng đáy về hàng điểm nền. Mọi cờ E7 phải đo tâm cụm điểm theo hệ hộp, lệch quá 0,3 m thì dời hộp. Cờ nào giữ lại phải ghi số đo vào audit.
- Khi kiểm (K1 L5, K2 L1), ngoài cờ của `checks.py`, tìm thêm cụm điểm LiDAR chưa có hộp trong 30 m. Đây là lỗi E5 mà luật hiện tại không bắt được.
- Chỉ vẽ Shape, chỉ xoay ở view Top, và nhấn F5 sau mỗi lần chạy script sửa nhãn.
