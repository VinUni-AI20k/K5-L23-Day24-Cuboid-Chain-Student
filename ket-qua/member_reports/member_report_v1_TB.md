# Member report v1 · TB (plastma65)

Ghi sau vòng 2. Số liệu lấy từ snapshot, audit và tệp cổng QC đã nộp trên `main`, không lấy từ gold. Bản v0: `member_report_v0_TB.md`.

Vai vòng 2 (`schedule_r2.csv`): tác giả L2 (task 53), K1 L5 (task 54), K2 L1 (task 55). Vai chung: Sprint script (`checks.py`, `script_report.md`).

## Chỉ số cá nhân: kết quả vòng 2

Chỉ số chốt ở v0: số cờ `checks.py` còn lại trên snapshot tác giả L2, tính trên 10 cuboid. Đo bằng cùng bản `checks.py` của vòng 1 (commit `3b26458`, 8 luật, chưa có `R_BUS`), cùng 6 frame L2.

| | Vòng 1 `r1_L2_T` | Vòng 2 `r2_L2_T` | Mục tiêu |
| --- | --- | --- | --- |
| Cờ / cuboid | 18/56 (E2 10, E7 8) | 7/54 (E2 2, E7 5) | ≤ 8/56 |
| Trên 10 cuboid | 3,2 | **1,3** | ≤ 1,5 |

Tỷ lệ đạt mục tiêu = (1,3 − 3,2) / (1,5 − 3,2) = 1,12, giới hạn còn **1,0**. Cả 7 cờ còn lại đều có lý do giữ kèm số đo trong `flags_L2_r2_T.csv`. Đo bằng luật hiện tại (có `R_BUS`) cũng ra 7 cờ.

## Điểm yếu v0 và kết quả vòng 2

| Điểm yếu (v0) | Hành động đo được | Kết quả vòng 2 |
| --- | --- | --- |
| E2 chiếm 8/12 lỗi thật của bản T L2: giữ đáy pre-label vì cờ `R_DAY` sát ngưỡng | Mở view Side cho mọi cờ E2, không bỏ cờ chỉ vì sát ngưỡng | K1 (TD) ghi **0 lỗi E2** trên `r2_L2_T`; 2 cờ E2 còn lại có số đo (điểm thấp nhất ngang đáy hộp). Đạt |
| E7: 3 xe lệch 0,67–1,32 m bị gắn cờ nhưng không xử lý | Đo tâm cụm điểm theo hệ hộp, kiểm camera | K1 ghi **0 lỗi E7**. 4 cờ E7 giữ lại là xe LiDAR chỉ thấy một mặt; bản K2 cuối giữ đúng vị trí của tôi. Đạt |
| K1 L1 vòng 1 bỏ qua 17 cờ E7 tỷ lệ thấp, K2 tìm lại 11 lỗi | Không bỏ cờ nào khi chưa đo; khi kiểm, tìm thêm cụm điểm chưa có hộp trong 30 m (E5) | K1 L5: gom cụm điểm ngoài hộp rồi chiếu camera, tìm được **1 E5 nặng** mà bản T bỏ sót; K2 (TC) không tìm thêm lỗi nào trên `r2_L5_K1` (93/93 hộp giữ nguyên). K2 L1: đo và chiếu camera đủ 17 cờ trên `r2_L1_K1`, sửa 8, giữ 9 có số đo; tìm thêm **2 E5** (1 nặng ở 20,6 m). Đạt |
| Thao tác CVAT: 2 hộp Track, 5 hộp nghiêng, xuất lại 3 lần | Chỉ vẽ Shape, chỉ xoay ở view Top | `fix_tilt` báo 0 hộp nghiêng ở cả task 53 và 54; mọi hộp là Shape. Đạt |

## Lỗi thật trên bản T của tôi (audit lượt 2)

| | Vòng 1 (TC kiểm, `r1_L2_T`) | Vòng 2 (TD kiểm, `r2_L2_T`) |
| --- | --- | --- |
| Lỗi thật / cuboid | 12/56 | 12/54 |
| Theo mã | E2 8, E7 3, E6 1 | **E1 8**, E3 2, E6 2 |
| Mức | 12 chính | **8 nặng**, 4 chính |
| Nguồn | PL 6, T 6 | PL 6, T 6 |

Số lỗi thật không giảm. Lỗi đáy và lệch tâm đã hết, nhưng xuất hiện **8 hộp ngược đầu 180°** (E1 nặng). Cả 8 hộp có hướng do pre-label hoặc tôi giữ nguyên, ngược chiều các xe cùng làn. `checks.py` không bắt được loại lỗi này vì hộp xoay 180° vẫn song song cụm điểm, và tôi chỉ kiểm hướng khi có cờ.

## Việc đã làm ở vòng 2

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L2 | T | `r2_L2_T.csv` 54 cuboid (task 53). Cổng QC: 13 dòng, sửa 6 (xóa 1 hộp ma, thu rộng 2 Bus theo CR-L2-02, nâng cao 2 người), giữ 7 có số đo. Chỉ số 3,2 → 1,3 |
| L5 | K1 | `r2_L5_K1.csv` 93 cuboid (task 54). Thêm 1 Pedestrian bị sót (E5 nặng), ghi 2 cờ nhầm có lý do. 3 dòng audit lượt 2 |
| L1 | K2 | `r2_L1_K2.csv` 103 cuboid (task 55). 12 lỗi thật trên `r2_L1_K1`: **1 E1 nặng** (xe ngược đầu, s03f18 6197), **1 E4 nặng** (Car đặt trên 2 người đi bộ, thay bằng 2 Pedestrian), **2 E5** (1 nặng), 2 E7, 6 E3. Cổng QC: 17 → 9 cờ, cả 9 giữ có số đo (`flags_L1_r2_K2.csv`). 19 dòng audit lượt 3 (12 lỗi, 7 cờ nhầm) |
| Sprint script | — | Thêm `R_BUS` (CR-L2-02, luật thứ 9). `script_report.md`: đo vòng 1 trên đủ 5 phần việc (recall 50/98 → 70/98 sau chỉnh luật), mục 8–9 vòng 2 trên L2, L3, L5 |
| Kiểm chuyền | — | So snapshot giữa các lượt, phát hiện K2 L2 bản đầu nạp nhầm `r2_L2_T` (mất 8 hộp K1 đã xoay, 2 hộp ma) và 3 xe bị dời vào tâm cụm điểm; TC làm lại, bản cuối khớp K1 52/52. Phát hiện `r2_L3_K1` dựng từ bản T cũ nên mất 3 Bus đã sửa |

## Kết luận

1. Chỉ số cá nhân đạt mục tiêu: cờ trên 10 cuboid giảm 3,2 → 1,3 (mục tiêu ≤ 1,5), tỷ lệ đạt 1,0. Lỗi E2 và E7 thật trên bản T giảm từ 11 xuống 0.
2. Lỗi thật trên bản T giữ nguyên 12 (12/56 → 12/54) và nặng hơn: 8/12 là ngược đầu 180°. Chỉ số dựa trên cờ script không phản ánh được lỗi script không có luật.
3. Áp dụng ngay bài học E1 khi làm K2 L1: so hướng mọi xe với các xe cùng làn và chiếu camera, bắt được 1 xe ngược đầu và 1 hộp Car đặt nhầm trên người đi bộ mà không luật nào gắn cờ. Hành động tiếp theo: làm bước này cho mọi hộp xe trước khi lưu (mục tiêu 0 lỗi E1); đề xuất thêm luật vào `checks.py`: hướng hộp lệch khoảng 180° so với trung vị hướng các xe cùng làn thì gắn E1.
