# Báo cáo đánh giá script kiểm lỗi (`checks.py`) · Nhóm T12

- **Đầu mối script:** `quangts2531` (phối hợp cùng cả nhóm T12 xây dựng và đối chiếu trên `Data-VF`).
- **Tổng số luật (≥ 6 luật yêu cầu):** **8 luật** (3 luật starter `R_DAY`, `R_SIZE`, `R_PTS` + 5 luật mới của nhóm `R_OVERLAP`, `R_GROUND_GHOST`, `R_YAW_PCA`, `R_CENTER_SHIFT`, `R_OPPOSING_FLOW`).

## 1. Kết quả tổng hợp vòng 1 (`ket-qua/script_eval_r1.json`)

- **Snapshot đã chạy (10 tệp `_T` và `_K1`, không đo trên `_K2`):** `r1_L1_T/K1`, `r1_L2_T/K1`, `r1_L3_T/K1`, `r1_L4_T/K1`, `r1_L5_T/K1`.
- **Recall tổng:** `0.581` (**58,1%**, tử số = `68`, mẫu số `audit_so_duoc` = `117`).
- **Precision tối thiểu tổng:** `0.500` (**50,0%**, tử số = `68`, mẫu số `co` = `136`).
- **Audit ngoài mẫu (không có `box_id` trong snapshot):** `{"E5": 3}` (3 xe tải thiếu hộp do K1/K2 bổ sung ở `s05f41`, `s03f08`, `s04f36`).

### Bảng theo mã lỗi (vòng 1)

| Mã lỗi | Audit so được | Số cờ | Khớp | Recall (tử/mẫu) | Precision tối thiểu (tử/mẫu) |
| --- | ---: | ---: | ---: | --- | --- |
| `E1` | 10 | 43 | 8 | `0.800` (80,0% · `8/10`) | `0.186` (18,6% · `8/43`) |
| `E2` | 44 | 49 | 40 | `0.909` (90,9% · `40/44`) | `0.816` (81,6% · `40/49`) |
| `E3` | 4 | 5 | 4 | `1.000` (100,0% · `4/4`) | `0.800` (80,0% · `4/5`) |
| `E4` | 8 | 0 | 0 | `0.000` (0,0% · `0/8`) | `null` (`0/0` — không có luật LiDAR cho E4) |
| `E6` | 9 | 9 | 1 | `0.111` (11,1% · `1/9`) | `0.111` (11,1% · `1/9`) |
| `E7` | 15 | 30 | 15 | `1.000` (100,0% · `15/15`) | `0.500` (50,0% · `15/30`) |
| `E8` | 27 | 0 | 0 | `0.000` (0,0% · `0/27`) | `null` (`0/0` — E8 cần ảnh camera) |

### Bảng theo từng luật (vòng 1)

| Luật | Loại | Số cờ | Khớp audit | Precision tối thiểu (tử/mẫu) | Nhận xét hiệu quả |
| --- | --- | ---: | ---: | --- | --- |
| `R_DAY` | Starter | 49 | 40 | `0.816` (`40/49`) | Mạnh nhất, bắt 90,9% lỗi `E2` thực tế |
| `R_SIZE` | Starter | 5 | 4 | `0.800` (`4/5`) | Rất ít cờ nhầm, bắt 100% lỗi `E3` (`4/4`) |
| `R_CENTER_SHIFT` | Luật mới | 30 | 15 | `0.500` (`15/30`) | Bắt 100% lỗi lệch tâm `E7` (`15/15`) |
| `R_OPPOSING_FLOW` | Luật mới | 15 | 3 | `0.200` (`3/15`) | Bắt trúng các ca ngược đầu 180° (`E1` nặng) cùng làn |
| `R_PTS` | Starter | 5 | 1 | `0.200` (`1/5`) | Nhạy với xe thật bị che khuất thưa điểm |
| `R_YAW_PCA` | Luật mới | 30 | 5 | `0.167` (`5/30`) | Bắt tốt lệch góc `> 30°`, dễ nhiễu khi xe có hình chữ L thưa |
| `R_GROUND_GHOST` | Luật mới | 4 | 0 | `0.000` (`0/4`) | Bắt được 3 bụi cây thật ở `r0`, nhưng bị hụt ở `r1` khi tán lá cao > 0,25 m |
| `R_OVERLAP` | Luật mới | 0 | 0 | `null` (`0/0`) | Không có hộp trùng `IoU > 0,30` trên dữ liệu thật sau NMS |

## 2. Kết quả đo lại vòng 2 & hiệu quả cổng QC (`ket-qua/script_eval_r2.json`)

- **Recall tổng vòng 2:** `0.462` (**46,2%**, `6/13`); **Precision tối thiểu vòng 2:** `0.115` (**11,5%**, `6/52`).
- **Hiệu quả cổng QC theo từng mã lỗi ở vòng 2:**
  - `E1`: Recall **`1.000` (`2/2`)**, Precision `0.077` (`2/26`) — đặc biệt `R_OPPOSING_FLOW` bắt trúng ca **xe buýt ngược đầu 180°** `r2_L2_T.csv / s05f41 / #4831`.
  - `E7`: Recall **`1.000` (`4/4`)**, Precision `0.333` (`4/12`) — `R_CENTER_SHIFT` bắt trọn cả 4 lỗi lệch tâm còn sót.
  - `E2`: `audit = 5` (đều là tinh chỉnh nhẹ `0,21–0,29 m` theo `DX-01`), `co = 0` → `precision_toi_thieu = null` (`0/0`), chứng minh cổng `R_DAY` đã triệt tiêu 100% lỗi đáy `> 0,30 m` trước khi chuyền.
  - `E6`: `audit = 0`, `co = 14` → `recall = null` (`0/0`), toàn bộ cờ `R_PTS`/`R_GROUND_GHOST` còn lại đều đã được kiểm camera xác nhận là xe thật bị che khuất nên ghi lý do giữ lại.
  - `E8`: `audit = 2`, `co = 0` → `precision_toi_thieu = null` (`0/0`) do thuộc tính che khuất đo từ ảnh camera.

## 3. Minh họa cờ đúng, cờ nhầm (đã soi `bev_viz.py` & camera) và ca tự tạo

### 3 ví dụ cờ đúng trên dữ liệu thật (`khop_audit = 1`)
1. **`r1_L1_K1.csv / s01f08 / #4437` (`E2` · `R_DAY`):** K1 kéo nhầm hộp nâng lên `+0,42 m` so với mặt đường (`nguon_loi = K1`); `R_DAY` gắn cờ chính xác và K2 hạ về sát mặt đường.
2. **`r1_L1_T.csv / s05f01 / #4518` (`E1` · `R_YAW_PCA` & `E7` · `R_CENTER_SHIFT`):** Xe tải đầu xanh bị PointPillars gắn lệch góc và lệch tâm; cả hai luật mới đều bắt trúng và K1/K2 đã chỉnh chuẩn.
3. **`r2_L2_T.csv / s05f41 / #4831` (`E1 nặng` · `R_OPPOSING_FLOW`):** Xe buýt mới bổ sung bị ngược đầu 180° so với dòng xe cùng làn; cổng QC `R_OPPOSING_FLOW` phát hiện ở vòng 2, K1 đối chiếu `cam05` xác nhận và xoay lại đúng chiều.

### 2 ví dụ cờ nhầm đã kiểm chứng qua `bev_viz.py` + ảnh camera (`khop_audit = 0`)
1. **`r1_L2_K1.csv / s05f37 / #4566` (`E6` · `R_GROUND_GHOST`):** Mở `ket-qua/bev/r1_L2_T` và `cam09` cho thấy đây là xe con thật nằm phía sau dải cây phân cách nên phần lớn tia LiDAR bị tán cây chặn; nhóm giữ nguyên hộp và từ chối đề xuất xóa tự động `DX-05`.
2. **`r1_L4_T.csv / s03f08 / #4683` (`E1` · `R_OPPOSING_FLOW` & `R_YAW_PCA`):** Mở `cam09` xác nhận đây là sedan đỏ chạy làn đối diện hướng thẳng về camera (mũi tên hộp khớp đèn trước); cờ nhầm phát sinh vì xe chạy gần mép dải phân cách nằm trong bán kính kiểm cùng làn `|v| ≤ 2,2 m` và góc nhìn trực diện tạo cụm điểm mặt trước vuông góc trục xe.

### Minh họa luật mới thiếu ca khớp thật (tách riêng ngoài số đo `script_eval`)
- Do `R_OVERLAP` có `co = 0` (pre-label đã qua NMS `0,01`) và `R_GROUND_GHOST` có `khop = 0` trên `r1` (nhưng bắt đúng 3 hộp ma bụi cây `#4469`, `#4525`, `#4612` trên `r0`), nhóm đã kiểm thử độc lập trên cảnh điểm tổng hợp tại `local/test_checks_t12.py` (pass 3/3 test):
  - `R_OVERLAP`: hai hộp `Car` chồng nhau tại `(10.0, 0.0)` và `(10.2, 0.1)` (`BEV-IoU ≈ 0,88 > 0,30`) → gắn cờ `E6` chính xác; 0 cờ nhầm trên 4 xe chuẩn.
  - `R_GROUND_GHOST`: hộp `Car` tại `(15.0, 15.0, z=-1.00)` chứa > 20 điểm mặt đất và 0 điểm trên `ground + 0,25 m` → gắn cờ `E6` chính xác (trong khi `R_PTS` bỏ qua vì ≥ 5 điểm).

## 4. Giải thích `null` và giới hạn bỏ sót

- **Giải thích `null`:** Theo đúng chuẩn `script_eval.py`, `precision_toi_thieu = null` khi luật/mã lỗi không sinh cờ nào (`co = 0`, vd. `E4`, `E8` cả hai vòng và `E2` vòng 2), và `recall = null` khi nhật ký vòng đo không còn dòng lỗi nào thuộc mã đó (`audit = 0`, vd. `E6` vòng 2).
- **Giới hạn bỏ sót:** Script thuần LiDAR trên hộp sẵn có nên không phát hiện được `E5` (vật chưa có hộp, vd. 3 `Truck` ngoài mẫu vòng 1), `E4` (phân lớp `Car/Truck/Cyclist` cần kết cấu ảnh camera) và `E8` (`occluded` cần ảnh camera). Do đó cổng QC luôn đi kèm bước đối chiếu camera và quét frame ở QC 5.
