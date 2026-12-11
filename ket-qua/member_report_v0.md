# Member report v0 · nhóm Shrimp (L3)

Gộp 5 báo cáo cá nhân viết trước vòng 2, theo thứ tự TA, TB, TC, TD, TE. Bản gốc từng người ở `ket-qua/member_reports/`.

# Member report v0 · TA (doantunglam)

Ghi trước vòng 2. Số liệu lấy từ snapshot và `audit_log_r1.csv` đã nộp (118 dòng), không lấy từ gold. Hai bảng dưới do `scripts/audit_report.py` in ra; lượt K2 của L2 và hai lượt của L3 chưa có nên chưa tính.

## Bảng 1 · Mã lỗi × tác giả (nguồn lỗi `T`)

| Tác giả | E2 | E3 | E4 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TA (L1) | 2 | 3 | 2 | 0 | 17 | 0 | 24 |
| TB (L2) | 3 | 0 | 0 | 1 | 4 | 0 | 8 |
| TD (L4) | 1 | 2 | 0 | 31 | 0 | 0 | 34 |
| TE (L5) | 4 | 2 | 3 | 0 | 0 | 1 | 10 |
| TC (L3) | chưa có audit | | | | | | |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (K1 bỏ, K2 mới bắt; nguồn `T` hoặc `PL`)

| Người kiểm (K1) | E2 | E3 | E4 | E5 | E6 | E7 | Tổng bỏ lọt |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| TA (K1 L5) | 0 | 0 | 0 | 3 | 0 | 0 | 3 |
| TB (K1 L1) | 1 | 0 | 1 | 0 | 0 | 17 | 19 |
| TE (K1 L4) | 1 | 2 | 0 | 0 | 9 | 0 | 12 |
| TC (K1 L2), TD (K1 L3) | chưa có audit | | | | | | |

## Điểm yếu vòng 1 của TA

**Vai tác giả (L1, `r1_L1_T.csv`, 100 cuboid).** TB và TC ghi 26 dòng lỗi (24 nguồn `T`, 2 nguồn `PL`). **E7 (lệch tâm) chiếm 17/26 dòng (65%)**, còn lại E3 ×3, E2 ×2, E4 ×2, E5 ×2. `checks.py` đã gắn đúng 17 cờ `R_LECH` trên snapshot này từ trước khi nộp, nhưng tôi coi cờ này là chưa hiệu chỉnh và bỏ qua. TC đo lại và dời 12/17 hộp từ 0,33 đến 1,43 m, tức hơn 7/10 cờ là lệch tâm thật. Chỉ có mức `chinh` (18) và `nhe` (8), không có lỗi nặng.

**Vai K1 (L5).** Tôi sửa 24 lỗi trên `r1_L5_T.csv`, nhưng TB (K2) vẫn tìm thêm **3 vật thiếu (E5)** ở s04f24 mà cả T và tôi đều bỏ qua: hai Cyclist đi xe máy ở khoảng 15 m và 19 m, một Pedestrian ở khoảng 24 m. Tôi dò hộp có sẵn theo cờ của `checks.py` và camera trước, không dò các cụm điểm LiDAR chưa có hộp.

## Chỉ số cá nhân (chốt trước vòng 2)

**Số cờ E7 (`R_LECH`) của `checks.py` trên snapshot tác giả của tôi, tính trên 10 cuboid trong 50 m: vòng 1 = 17/98 = 1,73; mục tiêu vòng 2 ≤ 0,85 (khoảng ≤ 8 cờ trên cùng 98 cuboid).**

Cách đo: `python ket-qua/checks.py ket-qua/snapshots/r2_L1_T.csv --data-vf <Data-VF>`, đếm cờ `luat = R_LECH`, chia cho `cuboid` in ra, nhân 10. Cùng phần việc L1, cùng 6 frame (lịch vòng 2 vẫn giao L1 cho tôi làm T), cùng luật. Nếu guideline v1 đổi ngưỡng `R-KT-1`, vẫn đo bằng ngưỡng của `checks.py` vòng 1 để so được.

**Chỉ số phụ (vai K1 ở vòng 2, L4):** số vật thiếu (E5) mà K2 tìm ra sau lượt của tôi, vòng 1 = 3; mục tiêu ≤ 1.

## Việc đã làm

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L1 | T | `r1_L1_T.csv` 100 cuboid từ pre-label cấu hình đã chỉnh (task 35); sửa tay 6 hộp nghiêng, đổi 1 Car thành Truck, tách 1 hộp chứa 2 người |
| L5 | K1 | `r1_L5_K1.csv` 89 cuboid (so với T: giữ 70, sửa 18, xóa 1, thêm 1; tiết kiệm 88,4%); cờ 32 → 0; 24 dòng audit; task 36 |
| L4 | K2 | `r1_L4_K2.csv` 79 cuboid (so với K1: giữ 76, sửa 3, xóa 9; tiết kiệm 94,7%); 13 dòng audit (9 hộp ma E6 do pre-label sinh); task 37 |
| Lead | — | gộp 27 PR (của cả nhóm, kể cả của tôi); duyệt CR-L2-01, 02, 03; sửa định dạng `audit_log_r1.csv` (31 dòng sai số cột) |

## Thay đổi sẽ thử ở vòng 2

- **Không bỏ qua `R_LECH`.** Trước khi nộp snapshot T, chạy `checks.py`. Với mỗi cờ `R_LECH`, đối chiếu tâm hộp với cụm điểm ở view Top và Side, rồi dời hộp nếu lệch quá 0,3 m (`R-KT-1`). Chỉ bỏ qua khi đã đo và thấy dưới ngưỡng.
- **Quét vật thiếu trước khi chốt K1.** Mỗi frame, xem các điểm LiDAR không nằm trong hộp nào ở view Top (hai bên đường, xa 15–25 m), đối chiếu 9 camera để tìm người, xe máy, xe đạp chưa có hộp, rồi mới nộp.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc

| Mã lỗi | Số lần | Quy tắc gây ra | Mã đề xuất |
| --- | ---: | --- | --- |
| E6 hộp ma | 32 (TD 31, TB 1) | pre-label sinh hộp ma trên hàng cây bên đường, chưa có quy tắc kiểm | chưa có đề xuất |
| E7 lệch tâm | 21 (TA 17, TB 4) | `R-KT-1` ngưỡng 0,3 m, cờ `R_LECH` bị coi là chưa tin cậy | chưa có đề xuất |
| E2 đáy | 10 (TA 2, TB 3, TD 1, TE 4) | `R-DAY-1` | `guideline_v1_de_xuat_TC.md` đổi `R-DAY-1` (chưa gắn mã CR) |
| E3 kích thước | 7 (TA 3, TD 2, TE 2) | bảng kích thước Bus, `R-KT-1` | CR-L2-02 |
| E4 lớp | 5 (TA 2, TE 3) | `R-RL-1` | CR-L2-01 |
| E8 che khuất | 1 (TE) | `R-CK-1` | CR-L2-03 |

E6 và E7 là hai nhóm lỗi nhiều nhất nhưng chưa có đề xuất nào; cần soạn trước vòng 2.

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp, không dùng để xếp hạng.

---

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

---

# Member report v0 · TC (duchanhdev)

Ghi trước vòng 2. Số liệu lấy từ các snapshot đã nộp, không lấy từ gold.

## Chỉ số cá nhân (chốt trước vòng 2)

**Số hộp lệch tâm (E7) còn sót trong hộp của lượt kiểm tôi phụ trách: mục tiêu giảm từ 19 xuống ≤ 12 ở vòng 2, cùng định nghĩa (cờ E7 của `checks.py` trên snapshot sau khi tôi kiểm, mẫu số là số hộp có ≥ 10 điểm trong vành quanh hộp).**

Cách đo: chạy `checks.py` trên snapshot của lượt kiểm, đếm cờ có `ma_loi = E7`, chia cho số hộp có điểm. Vòng 1 tôi đo được 19 cờ E7 khi bắt đầu kiểm L1 K2 (bản K1 của TB có 17 E7 ở L1; cộng thêm 2 E7 ở L2 K1) và còn 12 cờ sau khi sửa.

## Việc đã làm

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L3 | T | `r1_L3_T.csv`: 104 cuboid (giữ 71, sửa 12, xóa 73, thêm 21); `flags_L3_r1_T.csv`: 33 cờ |
| L2 | K1 | `r1_L2_K1.csv`: 55 cuboid (sửa 11 hộp, xóa 1 hộp ma); task 69 |
| L1 | K2 | `r1_L1_K2.csv`: 102 cuboid (dời 11 hộp, hạ 1 hộp); task 70 |
| Guideline | — | v0 có Bảng 4.3; đề xuất v1 áp CR-L2-01/02/03 |

## Thay đổi sẽ thử ở vòng 2

- Đo cụm điểm theo hệ hộp trước khi mở ảnh camera cho mọi cờ E7 (đã dùng ở L1 K2, sẽ làm với K1 L4 và K2 L2), để chỉ mở ảnh khi số đo chưa kết luận.
- Ghi audit ngay trong lúc kiểm, mỗi lỗi một dòng có mã và số đo, thay vì ghi sau.

---

# Member report v0 · TD (thinhnguyen83205)

Ghi trước vòng 2. Số liệu lấy từ snapshot và audit đã nộp, không lấy từ gold.

## Điểm yếu vòng 1 (từ audit K1 của TE trên L4)

TE ghi 33 dòng lỗi trên `r1_L4_T.csv` (119 cuboid). **E6 (hộp ma) chiếm 31/33 dòng (94%)**. Các dòng còn lại là E2 1 dòng và E3 1 dòng, cùng nằm ở hộp 30874.

Nguồn của 31 hộp ma:
- 27 hộp là hộp tôi tự thêm mới. Tôi thêm 37 hộp không có trong `r0_L4.csv`, vậy 27/37 = 73% hộp thêm mới là hộp ma.
- 4 hộp là pre-label tôi giữ lại mà không xóa.

Theo ghi chú của TE, camera không thấy vật, còn cụm điểm LiDAR là cây và hàng rào. 28/31 hộp ma nằm trong 30 m. Chúng tập trung ở s03f55 (9 hộp), s01f48 (8), s02f35 (8) và s03f13 (6).

| Mã | Số dòng | Ghi chú |
| --- | ---: | --- |
| E6 hộp ma | 31 | 27 hộp thêm mới, 4 hộp pre-label giữ lại |
| E2 đáy | 1 | 30874, đáy lệch 0,52 m |
| E3 kích thước | 1 | 30874, chiều cao 1,30 → 1,59 m |

`checks.py` chạy trên cùng snapshot gắn 46 cờ cho 119 cuboid. Luật R_LECH (E7) gắn 40 cờ và trùng 25/31 hộp ma, vì hộp đặt trên cây hoặc hàng rào thì tâm hộp lệch khỏi cụm điểm. R_PTS (E6) chỉ gắn 1 cờ. Như vậy luật E6 hiện tại không bắt được loại hộp ma này, còn R_LECH là dấu hiệu tốt hơn.

## Chỉ số cá nhân (chốt trước vòng 2)

**Số dòng E6 mà K1 ghi trên snapshot tác giả của tôi (`r<n>_L4_T.csv`), tính trên 10 cuboid: vòng 1 = 31/119 = 2,61; mục tiêu vòng 2 ≤ 0,80.**

Cách đo: đếm các dòng `audit_log_r<n>.csv` có `lat = L4`, `luot = 2`, `ma_loi = E6`, chia cho số cuboid của `r<n>_L4_T.csv`, nhân 10. Hai vòng dùng cùng phần việc L4, cùng 6 frame và cùng định nghĩa E6 ở mục 8.1.

Tôi ghi thêm hai số phụ để giải thích kết quả:
- tỷ lệ hộp tôi thêm mới bị ghi E6: vòng 1 là 27/37;
- số cờ R_LECH trên `r<n>_L4_T.csv`: vòng 1 là 40/119.

Khác biệt cần ghi rõ khi so hai vòng:
- vòng 2 bắt đầu từ `r1_L4_K2.csv`, mà bản này đã xóa phần lớn hộp ma;
- người kiểm K1 ở vòng 2 là TA, không phải TE.

Vì vậy số vòng 2 thấp hơn chưa chắc là nhờ hành động của tôi. Tôi sẽ báo riêng số hộp tôi thêm mới ở vòng 2 và số hộp trong đó bị ghi E6.

## Việc đã làm

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L4 | T | `r0_L4.csv` 182 pre-label → `r1_L4_T.csv` 119 cuboid: giữ 57, sửa 48, xóa 77, thêm 14 theo `prelabel.py cost`. Chi phí sửa 61,1 so với 119 nếu vẽ từ đầu, tiết kiệm 48,7%. Task 9. |
| L2 | K2 | Đang kiểm: `r1_L2_K1.csv` (55 cuboid) đã nạp vào task 12 trên máy TD. Số dòng audit và `r1_L2_K2.csv` sẽ bổ sung sau. |
| L3 | K1 | Đang kiểm: `r1_L3_T.csv` (104 cuboid) đã nạp vào task 11 trên máy TD, ID nối về bản gốc. Số dòng audit và `r1_L3_K1.csv` sẽ bổ sung sau. |
| QC5 | — | Công cụ lấy mẫu có hạn ngạch (≥ 60 cuboid, ≥ 10 mỗi phần việc, frame bẫy, dải 30–50 m, có seed), chốt danh sách quét E5 và cộng tổng cho `qc5.html`. Đã chạy thử trên bộ 30 frame. |

## Thay đổi sẽ thử ở vòng 2

- Chỉ thêm hộp khi thấy vật trên ảnh camera, hoặc khi cụm điểm có hình dạng xe hay người ở cả view Top lẫn view Side. Không thêm hộp cho cụm điểm sát cây hoặc hàng rào.
- Trước khi lưu, chạy `checks.py` và mở lại từng hộp bị R_LECH gắn cờ. Hộp không có vật thì xóa, hộp có vật thì chỉnh tâm.

---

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
