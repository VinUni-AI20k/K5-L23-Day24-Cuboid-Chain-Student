# Báo cáo sprint script · Day 24 · T3

## Đo trên audit LiDAR mô phỏng

Công cụ `script_eval.py` chạy đủ 8 snapshot T/K1 mỗi vòng. Đối chiếu cùng frame, ID và mã lỗi trên snapshot trước sửa. Audit dùng mặt phẳng nền cục bộ và ngưỡng E2 >0,30 m. Trong phép đo này, audit chỉ có các ca E2 đủ căn cứ hình học.

| Vòng | Audit đối chiếu được | Cờ duy nhất | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| 1 | 7 | 274 | 3 | 3/7 = 42,86% | 3/274 = 1,09% |
| 2 | 4 | 274 | 2 | 2/4 = 50,00% | 2/274 = 0,73% |

| Luật | Vòng 1 khớp/cờ | Vòng 2 khớp/cờ | Diễn giải |
| --- | ---: | ---: | --- |
| R_DAY | 3/222 | 2/222 | Precision tối thiểu lần lượt 1,35% và 0,90%. Đây là luật có ca khớp audit. |
| R_SIZE | 0/4 | 0/4 | Chờ xác nhận kích thước trên vật. |
| R_PTS | 0/14 | 0/14 | Cờ ít điểm, cần xem camera. |
| R_DUPLICATE | 0/0 | 0/0 | Precision `null` ở cả hai vòng. |
| R_HEADING | 0/16 | 0/16 | Trục LiDAR cần đối chiếu đầu đuôi trên camera. |
| R_CENTER | 0/18 | 0/18 | So biên điểm với vật ở Top. |

Recall theo mã khác E2 là `null` vì chưa có audit có thể đối chiếu. Các cờ chưa khớp gồm cả ca ngoài phạm vi audit. Tỷ lệ trên đo mức khớp với nhật ký mô phỏng, còn precision thực tế cần rà độc lập trên CVAT.

- **Ca bắt được:** L3 s01f45 #162 có sai lệch đáy −0,672 m theo 53 ô nền. K1 vòng 1 dịch z và giữ 277/281 điểm thân.
- **Ca bỏ sót:** L3 s01f47 #248 ở vòng 2 lệch −0,350 m theo 63 ô nền. Cổng ước lượng nền vành rộng không gắn cờ và K1 mô phỏng đã căn z từ phép đo cục bộ.
- **Cờ chờ phân xử:** L1 s04f12 #8003 chỉ có 4 điểm LiDAR trong hộp. Dùng camera để xác nhận có xe thật và phạm vi che khuất.

Đầu vào và tử số mẫu số chi tiết ở [vòng 1](script_eval_r1.json) và [vòng 2](script_eval_r2.json). [Cổng gắn cờ vòng 2](qc_gate_r2.csv) ghi số cờ ở cả 12 snapshot. Bản K2 cuối có 137 cờ. Thiếu vật E5 được rà qua [nhật ký frame](qc5-frames.csv).

## Báo cáo gốc trước khi mô phỏng

Chạy sáu luật trên snapshot r0 và bản T vòng 1 của cả L1–L4, đối chiếu các luật gốc với starter ở các trường hợp đã so sánh và kiểm đường chạy chính thức của `script_eval.py` bằng ca tổng hợp. Code chạy với NumPy và đọc LiDAR từ Data-VF cục bộ.

## Luật kiểm

| Luật | Mã | Khi nào gắn cờ | Cần xác nhận |
| --- | --- | --- | --- |
| `R_DAY` | E2 | Khoảng cách từ đáy đến nền ước lượng lớn hơn 0,30 m. | Dùng điểm nền cạnh vật ở Side, nhất là nơi có dốc hoặc vỉa. |
| `R_SIZE` | E3 | Ít nhất một chiều ngoài khoảng tham chiếu của starter, có dung sai ±15%. | So với cụm điểm, lớp và Bảng 4.3. |
| `R_PTS` | E6 | Hộp có dưới 5 điểm LiDAR. | Quan sát vật ở camera. Vật thật có thể thưa điểm hoặc bị che. |
| `R_DUPLICATE` | E6 | Hai hộp cùng lớp và cùng frame có IoU BEV từ 0,65, phần giao dọc ít nhất 70% chiều cao hộp thấp hơn. | Luật đánh dấu cả hai ID để K1 xác định hộp dư. |
| `R_HEADING` | E1 | Trục dài của cụm LiDAR lệch quá 30° so với trục hộp Car, Truck hoặc Bus. Cần ít nhất 35 điểm, tỷ số phương sai trục dài/ngắn từ 4 và độ trải phù hợp với kích thước hộp. | Đối chiếu camera để xác định đầu, đuôi và yaw. Góc trục 180° trùng nhau trong phép đo này. |
| `R_CENTER` | E7 | Có ít nhất 50 điểm của xe. Sau khi bỏ 5% đuôi mỗi phía, độ trải đạt 75–115% cả chiều dài và chiều rộng hộp. Tâm biên điểm lệch quá 0,30 m theo một trục và vượt mặt hộp quá 0,15 m ở trục đó. | Dùng Top và camera kiểm phần thân bị khuất hoặc điểm nền lẫn vào. |

Hai luật hình học mới bỏ qua hộp đánh dấu `occluded` và cụm có hộp lân cận sát vùng đo. Cả sáu luật xử lý các hộp có tâm trong 50 m theo snapshot và xuất cờ để người kiểm xem lại.

## Chạy trên snapshot hiện có

Danh sách cờ theo snapshot, frame và ID để reviewer lọc là [`flags_r1_precheck.csv`](flags_r1_precheck.csv). Các dòng chỉ là hàng đợi kiểm tra tự động; chưa phải audit đã xác nhận.

| Snapshot | Frame | Hộp trong 50 m | R_DAY | R_SIZE | R_PTS | R_DUPLICATE | R_HEADING | R_CENTER | Cờ duy nhất |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `r0_L1.csv` | 6 | 148 | 34 | 1 | 8 | 0 | 6 | 2 | 51 |
| `r1_L1_T.csv` | 6 | 142 | 0 | 0 | 6 | 0 | 6 | 1 | 13 |
| `r0_L2.csv` | 6 | 168 | 46 | 2 | 2 | 0 | 6 | 5 | 61 |
| `r1_L2_T.csv` | 6 | 103 | 20 | 2 | 0 | 0 | 0 | 3 | 25 |
| `r0_L3.csv` | 6 | 250 | 93 | 3 | 1 | 0 | 2 | 5 | 104 |
| `r1_L3_T.csv` | 6 | 251 | 91 | 0 | 1 | 0 | 2 | 5 | 99 |
| `r0_L4.csv` | 6 | 230 | 91 | 2 | 6 | 0 | 1 | 0 | 100 |
| `r1_L4_T.csv` | 6 | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Tổng cộng 24 frame khác nhau, 1.335 lượt hộp trong tám snapshot và 453 cờ duy nhất theo snapshot, frame, ID và mã lỗi. Bốn bản tác giả vòng 1 có 539 hộp theo CSV và 137 cờ, trong đó 17 cờ thuộc luật mới. QC giới hạn phép đo ở các tâm hộp trong 50 m. Ba luật gốc cho đúng tập cờ của starter ở các trường hợp đã so sánh. L4 có 37 hộp ở bản tác giả so với 230 hộp ở r0; cần đọc kết quả cùng 196 lượt xóa và xác nhận từng trường hợp trong lượt K1.

Nguồn snapshot là L1 tại `36b515c`, L2 tại `91a25d8`, L3 tại `1243e16` và L4 tại `e9bef7c`. Chưa có snapshot K1 hoặc audit vòng 1 trên các nhánh đã kiểm tra. [L1](https://github.com/maawong-design/K5-L2-DAY24-999DoaHong-CuboidChain/commit/36b515c0322739c4f3dbfac54b1a3fb055eb4db4) · [L2](https://github.com/maawong-design/K5-L2-DAY24-999DoaHong-CuboidChain/commit/91a25d84bd25b75dd42c2504850202af8fc679ce) · [L3](https://github.com/maawong-design/K5-L2-DAY24-999DoaHong-CuboidChain/commit/1243e16f4b44c919e8d081a7b473cd386f3d883b) · [L4](https://github.com/maawong-design/K5-L2-DAY24-999DoaHong-CuboidChain/commit/e9bef7c82e1ae5d4b79baeb4512afad0530d208e)

| Mã ở bốn snapshot tác giả | Cờ duy nhất | Khớp audit | Recall | Precision tối thiểu |
| --- | ---: | --- | --- | --- |
| E1 | 8 | Chưa đo | `null` | `null` |
| E2 | 111 | Chưa đo | `null` | `null` |
| E3 | 2 | Chưa đo | `null` | `null` |
| E6 | 7 | Chưa đo | `null` | `null` |
| E7 | 9 | Chưa đo | `null` | `null` |
| **Tổng** | **137** | **Chưa đo** | `null` | `null` |

E3 có 2 cờ ở bản L2 T; E4, E5 và E8 có 0 cờ trong bốn bản tác giả. Precision theo từng luật cũng là `null` vì chưa có `audit_log_r1.csv` đã kiểm để xác định tử số khớp audit. Recall cần thêm mẫu số lỗi thật có đối chiếu được. Luật theo hộp hiện chưa quét vật thiếu hộp E5.

### Ca đối chiếu

- Ở `r0_L3.csv`, `R_DAY` gắn cờ `s01f45 #128` và `s01f47 #213`. Đo lại theo nền sát xe cho thấy đáy lệch lần lượt 0,35 m và 0,49 m. T3 đã chỉnh hai hộp trong `r1_L3_T.csv` và cờ của chúng đã hết. Đây là hai ca T3 đối chiếu khi gán nhãn. Chưa có nhãn xác nhận độc lập của K1/K2.
- `s01f44 #85` được `R_HEADING` gắn cờ vì trục chính lệch 35,0° trên 55 điểm. `s01f42 #32` được `R_CENTER` gắn cờ vì tâm biên điểm lệch 0,65 m dọc thân trên 600 điểm. Cả hai chờ T4 xem trong CVAT.
- `s01f46 #201` còn cờ `R_PTS` với 1 điểm. Đây là ca cần kiểm bằng camera trước khi quyết định xóa hộp. Chưa xác nhận được cờ nhầm trên snapshot thật.

## Kiểm thử có đáp án tổng hợp

Bộ test repo đạt **22 test và 12 subtest**. Ba luật mới đều có ca dương và ca đối chứng. Đường chạy `script_eval.py` trên cảnh tự tạo bắt đúng **3/3 lỗi audit** từ **4 cờ**, recall **100%**, precision tối thiểu **75%**.

| Luật | Ca tổng hợp | Khớp audit / cờ |
| --- | --- | ---: |
| `R_DUPLICATE` | Hai hộp trùng footprint và cao độ. Audit ghi hộp dư, luật cờ cả cặp. | 1/2 |
| `R_HEADING` | Trục hộp lệch 50°. Các góc 0°, 29°, 180° và 359° qua ca đối chứng. | 1/1 |
| `R_CENTER` | Tâm lệch 0,55 m. Ca 0,29 m và điểm chỉ còn một phía qua ca đối chứng. | 1/1 |

Hai luật hình học cũng qua đối chứng ít điểm, có hộp kề và có cờ che khuất. Dữ liệu tổng hợp chỉ dùng để kiểm hành vi của code.

## Chạy lại

```sh
python ket-qua/checks.py ket-qua/snapshots/r1_L3_T.csv --data-vf /path/to/Data-VF
python -m pytest -q
```

Khi T2 gom đủ audit và snapshot, chạy hai bản đầu vào cho từng phần việc theo lịch. Audit lượt 2 đối chiếu với `_T`, audit lượt 3 đối chiếu với `_K1`.

```sh
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv \
  --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --round 1 \
  --data-vf /path/to/Data-VF --out script_eval_r1.json --flags-out flags_eval_r1.csv
```
