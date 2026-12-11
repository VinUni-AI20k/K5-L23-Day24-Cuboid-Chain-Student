# Báo cáo script · nhóm Shrimp (L3) · Day 24

- Người giữ script: TB
- Tệp: `ket-qua/checks.py` (9 luật: 3 luật mẫu + 6 luật mới; `R_BUS` thêm sau khi chốt guideline v1)
- Đo bằng: `scripts/script_eval.py` trên snapshot `_T` (dòng audit lượt 2) và `_K1` (dòng audit lượt 3) của mọi phần việc trong lịch. Không đo trên `_K2`.
- Precision ở đây là **cận dưới**: cờ không có dòng audit có thể là lỗi người kiểm cũng bỏ sót. Cờ nhầm nêu ở mục 5 đã đối chiếu số đo cụm điểm và ảnh camera trên máy local (không đưa ảnh vào repo).
- **Phạm vi bản này:** L1, L4, L5 (đủ T, K1, K2 trên `main`). L2 còn thiếu `r1_L2_K2`, L3 còn thiếu `r1_L3_K1` và `r1_L3_K2`; sẽ chạy lại cả 5 phần việc khi đủ.
- **Chỉ đếm dòng audit `da_sua = co`.** `script_eval.py` đếm mọi dòng có `ma_loi`, kể cả dòng người kiểm ghi để xác nhận cờ nhầm (`da_sua = khong`, 7 dòng ở L1). Đếm cả các dòng đó thì cờ nhầm thành cờ đúng, nên bản này lọc trước khi chạy.
- `null` nghĩa là mẫu số bằng 0: recall `null` khi không có dòng audit đối chiếu được, precision `null` khi luật không gắn cờ nào.

## 1. Danh sách luật

| Luật | Mã | Ý tưởng | Ngưỡng | Giới hạn đã biết |
| --- | --- | --- | --- | --- |
| `R_DAY` (mẫu) | E2 | Đáy hộp so với mặt đường quanh hộp (bách phân vị 5 của điểm trong vành 4 m) | lệch > 0,3 m | Không có mặt đường rõ (dốc, ít điểm nền) thì bỏ qua |
| `R_SIZE` (mẫu) | E3 | Dài/rộng/cao ngoài khoảng của lớp | Bảng 4.3 ± 15% | Bus VF rộng ~2,90 m có thể sát biên |
| `R_PTS` (mẫu) | E6 | Ít điểm LiDAR trong hộp | < 5 điểm | Vật bị che hoặc ở xa cũng ít điểm, cần xem camera |
| `R_LOP` | E4 | Lớp không khớp kích thước theo [R-RL-1] | Car dài > 5,83 m hoặc cao > 2,31 m; Bus dài < 9 m; Pedestrian ngang > 1,2 m; Cyclist ngang < 1,0 m. Vòng 1 có thêm nhánh Truck ≤ 5,3 × 2,1 × 2,0 m, đã bỏ sau CR-L2-01 (mục 7) | Trùng một phần với `R_SIZE` (cùng hộp, khác mã); không phân biệt được xe tải nhỏ với Car (cần camera) |
| `R_LECH` | E7, E6 | Điểm của vật nằm sát ngoài mép hộp (vành 0,6 m, Pedestrian 0,3 m), bỏ điểm nền và điểm thuộc hộp khác | điểm ngoài ≥ 10 và > `E7_RATIO` (0,10) × điểm trong. Từ vòng 2: tỷ lệ > `E6_SPILL` (0,40) thì gắn E6 thay E7 (mục 7) | Vật không có hộp đứng sát (cột, tường, người) gây cờ nhầm; hộp quá nhỏ (E3) hoặc sai yaw (E1) cũng bị gắn cờ |
| `R_BUS` (từ vòng 2) | E3 | Bus theo CR-L2-02 ([R-KT-1], guideline v1) | rộng hộp ngoài 2,4–2,9 m, hoặc lệch rộng cụm điểm (p2–p98 theo trục ngang, vành 0,6 m, ≥ 30 điểm) > 0,2 m | Cụm lẫn cây, cột sát thân xe thì đo rộng hơn thật; xe chỉ thấy một mặt bên thì đo hẹp hơn thật |
| `R_TRUC` | E1 lệch hướng | Yaw so với trục chính (PCA) của cụm điểm | lệch > 30°, cần ≥ 30 điểm, cụm thuôn (λ1 ≥ 4λ2), độ dài cụm ≥ 0,6 × l | Không bắt được ngược đầu 180°; bỏ qua khi chỉ thấy mặt trước/sau |
| `R_NGUOC` | E1 ngược đầu | Ngược chiều với ≥ 2 xe cùng làn (song song ≤ 20°, lệch ngang ≤ 1,5 m, trong 15 m) đang cùng chiều nhau | lệch chiều > 150° | Recall thấp: xe đứng một mình hoặc làn chỉ có 2 xe không xét được |
| `R_TRUNG` | E6 hộp trùng | Hai hộp chồng nhau | BEV-IoU > 0,3; chỉ gắn cờ hộp ít điểm hơn | Hai vật thật sát nhau (người đứng cạnh xe đạp) có thể chồng hộp |

## 2. Vòng 1 · số đo tổng

Lệnh:

```powershell
$env:PYTHONUTF8=1; python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
```

| Chỉ số | Tử số | Mẫu số | Giá trị |
| --- | ---: | ---: | ---: |
| Recall (lỗi audit bị gắn cờ / lỗi audit đối chiếu được) | 39 | 86 | 0,453 |
| Precision tối thiểu (cờ khớp audit / tổng cờ) | 39 | 140 | 0,279 |
| Dòng audit ngoài mẫu (E5 không có hộp hoặc ID không có trong snapshot) | — | — | 6 (E5) |

Snapshot đã chạy: 6 tệp (`r1_L1_T`, `r1_L1_K1`, `r1_L4_T`, `r1_L4_K1`, `r1_L5_T`, `r1_L5_K1`), với `checks.py` của vòng 1 và 92 dòng audit `da_sua = co` của L1, L4, L5. Nếu chạy `script_eval.py` trên cả 99 dòng (gồm 7 dòng xác nhận cờ nhầm), số ra là recall 46/93 = 0,495 và precision 46/140 = 0,329, cao hơn thực tế.

## 3. Vòng 1 · theo mã lỗi

Mỗi lỗi đếm một lần dù nhiều luật cùng gắn cờ.

| Mã | Lỗi audit | Cờ | Khớp | Recall (khớp/audit) | Precision tối thiểu (khớp/cờ) | Ghi chú |
| --- | ---: | ---: | ---: | --- | --- | --- |
| E1 | 0 | 3 | 0 | `null` (0/0) | 0/3 | Không ai ghi lỗi E1 ở 3 phần việc này; 3 cờ `R_TRUC` chưa có ai mở lại |
| E2 | 21 | 22 | 19 | 19/21 | 19/22 | Luật tốt nhất |
| E3 | 8 | 10 | 4 | 4/8 | 4/10 | 4 lỗi E3 không bị gắn cờ: kích thước sai nhưng vẫn trong khoảng ±15% của Bảng 4.3 |
| E4 | 4 | 6 | 4 | 4/4 | 4/6 | 2 cờ nhầm là cùng một xe tải nhỏ có thùng (L1 s03f15) ở `_T` và `_K1` |
| E6 | 41 | 2 | 1 | 1/41 | 1/2 | Hộp ma trên cây, rào vẫn có nhiều điểm nên `R_PTS` không bắt; 31/41 hộp này bị `R_LECH` gắn E7 (sai mã) |
| E7 | 11 | 97 | 11 | 11/11 | 11/97 | Bắt đủ nhưng nhiều cờ; xem mục 7 |
| E5, E8 | 7 | — | — | không có luật | — | 6 dòng E5 không có hộp để gắn cờ; 1 dòng E8 là cờ `occluded`, chưa có luật |

## 4. Vòng 1 · theo luật

| Luật | Cờ | Khớp audit | Precision tối thiểu (khớp/cờ) | Cờ nhầm đã xác nhận bằng `bev_viz.py` |
| --- | ---: | ---: | --- | ---: |
| `R_DAY` | 22 | 19 | 19/22 | 0. Cờ L1 s03f15 4501 ở `_T` không có dòng audit vì K1 bỏ qua, nhưng K2 xác nhận lỗi thật (hạ 0,30 m) |
| `R_SIZE` | 10 | 4 | 4/10 | 0 (chưa mở 6 cờ còn lại) |
| `R_PTS` | 2 | 1 | 1/2 | 0 |
| `R_LOP` | 6 | 4 | 4/6 | 2 (cùng một xe tải nhỏ có thùng, L1 s03f15, ở `_T` và `_K1`) |
| `R_LECH` | 97 | 11 | 11/97 | 6 (L1 K2: TC ghi `da_sua = khong` cho 6 cờ E7) |
| `R_TRUC` | 3 | 0 | 0/3 | 0 (chưa mở) |
| `R_NGUOC` | 0 | 0 | `null` (0/0) | 0 |
| `R_TRUNG` | 0 | 0 | `null` (0/0) | 0 |

Ghi chú: 31 cờ `R_LECH` không khớp E7 lại nằm trên hộp mà audit ghi E6 (hộp ma trên cây, rào, chủ yếu ở L4). Luật thấy đúng hộp lỗi nhưng gán sai mã. Đây là căn cứ cho thay đổi `E6_SPILL` ở mục 7.

## 5. Ví dụ trong dữ liệu thật

Lấy từ `ket-qua/flags_eval_r1.csv`. Mở bằng `bev_viz.py` trên đúng snapshot ghi ở cột `snapshot`.

**Cờ đúng (tối đa 3)**

| # | Snapshot | Frame | ID | Mã | Luật | Bằng chứng |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `r1_L1_T.csv` | s05f09 | 4507 | E2 | `R_DAY` | Đáy Car cao hơn mặt đường ~0,95 m; camera cam01 thấy hộp nổi trên nóc xe. K1 hạ đáy về −1,95 (audit lượt 2) |
| 2 | `r1_L5_T.csv` | s05f15 | 1746 | E4 | `R_LOP` | Hộp Bus dài 4,6 m (< 9 m); camera cam03 thấy ô tô con. K1 đổi thành Car (audit lượt 2) |
| 3 | `r1_L1_K1.csv` | s01f39 | 5645 | E7 | `R_LECH` | Cụm điểm lệch −1,38 m theo chiều dài dù tỷ lệ điểm ngoài chỉ ~0,1; K2 dời hộp (audit lượt 3). Ca này cho thấy không được nâng `E7_RATIO` |

**Cờ nhầm (tối đa 2)**

| # | Snapshot | Frame | ID | Mã | Luật | Vì sao nhầm | Hành động với luật |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `r1_L1_T.csv` | s03f15 | 4420 | E4 | `R_LOP` | Xe tải nhỏ có thùng 5,19 × 1,88 × 1,99 m, camera thấy thùng sau cabin. Theo CR-L2-01 vẫn là Truck | Bỏ nhánh "Truck quá nhỏ" (mục 7) |
| 2 | `r1_L1_K1.csv` | s01f39 | 5650 | E7 | `R_LECH` | Hộp Cyclist đúng; điểm ngoài hộp là của 2 người đứng sát bên chưa có hộp (K1 đã thêm 2 Pedestrian, E5) | Giữ luật: cờ này dẫn người kiểm tới lỗi E5 bên cạnh |

Nếu dữ liệu thật thiếu ca, ghi số ca có thật ở đây: đủ ca.

## 6. Ca tự tạo minh họa luật mới (không tính vào số đo)

Cảnh tự tạo: mặt đường phẳng z = −1,7 m, 80 000 điểm nền, 9 cụm điểm xe đặc (800 điểm mỗi xe), 10 hộp. Không dùng dữ liệu VF.

| Ca | Hộp | Lỗi cố ý | Cờ script |
| --- | --- | --- | --- |
| Hộp đúng | 1 | không | không có cờ |
| Dời tâm | 2 | tâm dời 0,8 m theo chiều dài | `R_LECH` E7 |
| Sai yaw | 3 | yaw lệch 46° so với cụm điểm | `R_TRUC` E1, `R_LECH` E7 (từ vòng 2 là E6, vì tỷ lệ điểm ngoài > 0,40) |
| Ngược đầu trong làn | 4, 5, 6 | hộp 5 quay 180°, hộp 4 và 6 cùng chiều | `R_NGUOC` E1 chỉ ở hộp 5 |
| Hộp trùng | 7, 8 | hộp 8 chồng lên hộp 7 | `R_TRUNG` E6 chỉ ở hộp 8 |
| Sai lớp | 9 | xe 7,0 × 2,3 × 2,8 m gán Car | `R_LOP` E4, `R_SIZE` E3 |
| Ngược chiều làn bên | 10 | không (xe đứng riêng) | không có cờ |

Kết quả: 6/6 lỗi cố ý bị gắn cờ, 0 cờ trên 4 hộp đúng. Khi thử, ngưỡng E7 ban đầu là 0,25 và bỏ lọt hộp 2 (tỷ lệ ~0,17), nên đã hạ xuống 0,10.

## 7. Thay đổi luật sau vòng 1

Đo lại trên cùng 6 snapshot và 92 dòng audit của mục 2 sau khi đổi luật: recall 39/86 = 0,453 → **58/86 = 0,674**; precision 39/140 = 0,279 → **58/138 = 0,420**. Ngưỡng mới được chọn trên chính dữ liệu này, nên vòng 2 mới là phép đo độc lập.

| Luật | Thay đổi | Lý do (số đo) |
| --- | --- | --- |
| `R_LECH` | Tỷ lệ điểm ngoài/điểm trong > `E6_SPILL` = 0,40 thì gắn **E6** thay E7 | Cả 11 lỗi E7 thật có tỷ lệ ≤ 0,38; 19/31 hộp ma bị luật gắn cờ có tỷ lệ > 0,40. Sau khi đổi: E6 recall 1/41 → 20/41, precision 20/30; E7 precision 11/97 → 11/69, recall giữ 11/11 |
| `R_LECH` | Giữ `E7_RATIO` = 0,10 (không nâng lên 0,25 như dự định) | Nâng lên 0,15 thì chỉ còn 7/17 cờ khớp audit, lên 0,25 còn 3/17: lỗi E7 thật hay có tỷ lệ thấp (11–19%) dù xe lệch tới 1,5 m |
| `R_LOP` | Bỏ nhánh "Truck ≤ 5,3 × 2,1 × 2,0 m" | CR-L2-01 (guideline v1): xe tải nhỏ có thùng vẫn là Truck. Nhánh này chỉ gắn 2 cờ vòng 1, cả 2 nhầm; ở L2 có xe tải nhỏ dài 3,1 m (s03f01) nên không đặt được ngưỡng dài thay thế. E4 precision 4/6 → 4/4, recall giữ 4/4 |
| `R_DAY` | Chưa đổi | Precision 19/22, recall 19/21. Đề xuất của TC "mặt đường không ổn định thì ghi chưa kết luận" chưa có CR `da_duyet` nên không nằm trong `guideline_v1.md`; chỉ thêm điều kiện độ lệch chuẩn nếu CR đó được duyệt. |
| `R_BUS` (mới) | Thêm luật theo CR-L2-02 | Guideline v1 chốt luật Bus mới. Chạy trên 6 snapshot ở mục 2 ra 17 cờ, chỉ 2 khớp audit (L1 4497 rộng 3,87 m; L5 1746 rộng 2,54 m nhưng cụm ~1,85 m), vì vòng 1 kiểm theo v0 nên chưa ai coi rộng Bus là lỗi. Trên bộ v0 cuối (`r1_L1_K2`, `r1_L4_K2`) luật còn gắn cờ 7/8 Bus: 6 hộp rộng hơn cụm điểm 0,23–0,89 m (hộp 2,67–3,31 m, cụm 2,29–2,58 m); 1 hộp (L1 s02f07 5565) hẹp hơn cụm 0,22 m vì cụm lẫn cây và cột phía sau xe. Không tính `R_BUS` vào số trước/sau ở trên |

## 8. Vòng 2 · cổng QC

Trước khi chuyền mỗi phần việc, người vừa sửa chạy:

```powershell
$env:PYTHONUTF8=1; python ket-qua/checks.py ket-qua/snapshots/r2_L<n>_<luot>.csv --data-vf "DUONG_DAN_DATA_VF" --out local/gate_r2_L<n>_<luot>.csv
```

Phần việc còn cờ phải sửa hết hoặc ghi lý do giữ lại. Chưa qua cổng thì không chuyền.

| Phần việc | Lượt | Snapshot | Cờ | Đã sửa | Giữ lại | Lý do giữ lại |
| --- | --- | --- | ---: | ---: | ---: | --- |
| L1 | T | `r2_L1_T.csv` | … | … | … | … |
| L1 | K1 | `r2_L1_K1.csv` | … | … | … | … |
| L2 | T | `r2_L2_T.csv` | … | … | … | … |
| L2 | K1 | `r2_L2_K1.csv` | … | … | … | … |
| L3 | T | `r2_L3_T.csv` | … | … | … | … |
| L3 | K1 | `r2_L3_K1.csv` | … | … | … | … |
| L4 | T | `r2_L4_T.csv` | … | … | … | … |
| L4 | K1 | `r2_L4_K1.csv` | … | … | … | … |
| L5 | T | `r2_L5_T.csv` | … | … | … | … |
| L5 | K1 | `r2_L5_K1.csv` | … | … | … | … |

## 9. Vòng 2 · số đo và so với vòng 1

Lệnh:

```powershell
$env:PYTHONUTF8=1; python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "DUONG_DAN_DATA_VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

| Chỉ số | Vòng 1 (tử/mẫu) | Vòng 2 (tử/mẫu) | Ghi chú |
| --- | --- | --- | --- |
| Recall | …/… | …/… | |
| Precision tối thiểu | …/… | …/… | |
| Số cờ trên bộ v1 `r2_L*_K2.csv` (T7) | — | … | cờ còn lại sau cổng QC |

Khác biệt cần lưu ý khi so hai vòng: K1/K2 đổi chỗ, guideline v1 thay v0, luật đã chỉnh ở mục 7.

## 10. Kết luận

- Vòng 1 (L1, L4, L5): recall 39/86 = 0,453, precision tối thiểu 39/140 = 0,279. Lỗi bỏ sót lớn nhất là hộp ma E6: 40/41 lỗi không bị `R_PTS` bắt, vì hộp đặt trên cây và rào vẫn có nhiều điểm.
- `R_DAY` là luật đáng tin nhất: bắt 19/21 lỗi E2, 19/22 cờ đúng.
- `R_LECH` bắt đủ 11/11 lỗi E7 nhưng chỉ 11/97 cờ đúng mã. 31 cờ khác rơi đúng vào hộp ma (E6). Sau khi tách theo tỷ lệ 0,40, tổng recall lên 58/86 = 0,674 và precision lên 58/138 = 0,420.
- Không nâng ngưỡng E7: lỗi E7 thật có tỷ lệ điểm ngoài thấp (11–19%) dù xe lệch tới 1,5 m. Ở K1 L1 đã bỏ qua 17 cờ E7 tỷ lệ thấp, và K2 tìm lại 11 lỗi thật trong số đó.
- Theo CR-L2-02, phần lớn hộp Bus vòng 1 rộng quá: `R_BUS` gắn cờ 7/8 Bus trên bộ v0 cuối của L1, L4, trong đó 6 hộp rộng hơn cụm điểm 0,23–0,89 m. Tác giả vòng 2 cần thu rộng các hộp này về theo cụm điểm.
- (Bổ sung khi có L2, L3 và số đo vòng 2.)
