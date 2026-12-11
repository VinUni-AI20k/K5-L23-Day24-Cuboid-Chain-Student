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
