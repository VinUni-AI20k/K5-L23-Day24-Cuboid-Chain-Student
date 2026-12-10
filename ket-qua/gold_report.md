# Báo cáo đối chiếu Gold · Nhóm Day 24 (L1–L5)

> **Lưu ý bảo mật & minh bạch dữ liệu:** File này chỉ ghi các con số do Coach công bố trên màn hình khi chấm bộ khóa v1 (`ket-qua/snapshots/r2_L1_K2.csv` … `r2_L5_K2.csv`, tổng **361 hộp / 30 frame**). **Không đưa dữ liệu Gold, ảnh camera, ảnh CVAT hay ảnh BEV vào repo.** Tính đến thời điểm khóa nộp (11/12/2026), nhóm **chưa nhận bảng điểm Gold từ Coach** nên tuyệt đối không tự điền số giả; các ô chờ Coach công bố ghi rõ `Chờ Coach công bố`.

## 1. Bộ khóa v1 đầu vào cho chặng đối chiếu Gold

| Lát | File khóa v1 (`K2` Vòng 2) | Số hộp | Số frame | Trạng thái cổng QC `checks.py` |
| --- | --- | ---: | ---: | --- |
| L1 | `ket-qua/snapshots/r2_L1_K2.csv` | 98 | 6 | Giữ nguyên từ `r1_L1_K2` (97 hộp ≤ 50 m; 19 cờ chưa mở kiểm lại trực quan) |
| L2 | `ket-qua/snapshots/r2_L2_K2.csv` | 55 | 6 | Giữ nguyên từ `r1_L2_K2` (đã gồm 9 hộp bổ sung `5006–5014`) |
| L3 | `ket-qua/snapshots/r2_L3_K2.csv` | 59 | 6 | 1 cờ FP xác nhận giữ (`s03f35 #5464 E3/R_SIZE`, `ready_to_handoff`) |
| L4 | `ket-qua/snapshots/r2_L4_K2.csv` | 81 | 6 | **0 cờ** (đã sửa đủ 4 `E2`, 2 `E8`, xóa 1 hộp ma `E6 #4873`) |
| L5 | `ket-qua/snapshots/r2_L5_K2.csv` | 68 | 6 | 2 cờ FP xác nhận giữ (`s05f05 #3266 E2/E3`, đã xóa 5/5 hộp ego) |
| **Tổng** | **5 file khóa v1** | **361** | **30** | **Chờ Coach chạy đối chiếu Gold** |

## 2. Bảng số liệu đối chiếu Gold (bộ khóa v1 — cập nhật ngay khi Coach công bố)

| Chỉ số | Giá trị Coach công bố | Ngưỡng tham chiếu Rubric |
| --- | --- | --- |
| F1 · `Car` | Chờ Coach công bố | Theo lớp trên 30 frame |
| F1 · `Truck` | Chờ Coach công bố | Theo lớp trên 30 frame |
| F1 · `Bus` | Chờ Coach công bố | Theo lớp trên 30 frame |
| F1 · `Pedestrian` | Chờ Coach công bố | Theo lớp trên 30 frame |
| F1 · `Cyclist` | Chờ Coach công bố | Theo lớp trên 30 frame |
| **Weighted F1 (theo số hộp Gold)** | **Chờ Coach công bố** | `0đ` nếu `≤ 0,50` → `15đ` nếu `≥ 0,85` |
| **Số ca ngược đầu (`> 90°`)** | **Chờ Coach công bố** | `0` → 4đ · `1` → 3đ · `2` → 1đ · `≥ 3` → 0đ |
| **Sai số đáy `z` trung bình (m)** | **Chờ Coach công bố** | Đạt tối đa khi `≤ 0,20 m` |
| **Sai số kích thước tương đối lớn nhất TB (%)** | **Chờ Coach công bố** | Đạt tối đa khi `≤ 15%` |

## 3. Chuyển trạng thái qua các lượt kiểm (`T → K1`, `K1 → K2`)

| Lượt chuyển | Bắt thật (sai → đúng) | Gây thêm (đúng → sai) | Bỏ lọt (sai → sai) | Ghi chú |
| --- | --- | --- | --- | --- |
| `T → K1` (Vòng 2) | Chờ Coach công bố | Chờ Coach công bố | Chờ Coach công bố | Audit nội bộ ghi nhận `1` ca `E2` sửa ở `K1 L3` (`s03f05 #5429`), `0` ca gây thêm |
| `K1 → K2` (Vòng 2) | Chờ Coach công bố | Chờ Coach công bố | Chờ Coach công bố | Audit nội bộ ghi nhận `7` ca sửa ở `K2 L4` (`4 E2`, `1 E6`, `2 E8`), `0` ca gây thêm |

## 4. Ba nhận xét có số về rủi ro sai lệch so với Gold (từ dữ liệu thật Vòng 1–2)

1. **Lỗi hệ thống còn nguy cơ tồn tại khi đối chiếu Gold:** Trong **75 dòng audit** cộng dồn cả hai vòng (`67` Vòng 1 + `8` Vòng 2), nhóm lỗi chiếm tỷ trọng cao nhất là **`E8` che khuất (`35/75 = 46,7%`)**, tiếp đến là **`E5` thiếu vật (`10/75 = 13,3%`)**, **`E6` hộp ma (`10/75 = 13,3%`)** và **`E2` lệch đáy (`9/75 = 12,0%`)**. Riêng lát `L1` (`r2_L1_K2.csv`, 98 hộp) vẫn còn **19 cờ `checks.py`** (`18 E8`, `1 E3`) chưa mở kiểm lại trực quan ở Vòng 2 và `s03f15 #5453` (`Cyclist`, `l=0,46 m < w=1,28 m`) chưa xác minh hướng trên camera — đây là các vị trí có xác suất mất F1 cao nhất khi chấm Gold.
2. **Thao tác dễ gây thêm lỗi (`gây thêm`) và biện pháp phòng đã áp dụng:** Nhóm phát hiện lỗi kỹ thuật của `scripts/prelabel.py push` tự đặt lại thuộc tính `occluded = 0` khi đẩy CSV sang task CVAT mới (từng ảnh hưởng **12 hộp `occluded=1`** ở `L3 K2` Vòng 1) và lỗi chỉ kéo đáy không kiểm nóc làm sai chiều cao `h`. Biện pháp phòng đã đưa vào `guideline_v1.md` (`[DX-QUANG-02]`, `[DX-QUANG-03]`): luôn lưu bảng đối chiếu ID & giữ nguyên `occluded` khi chuyền máy, đồng thời kiểm cả đáy và nóc ở Side/Front trước khi đổi `h` (đã giữ `0` ca `nguon_loi = K1` ở cả hai vòng).
3. **Đồng thuận 3 người không đồng nghĩa với đúng Gold:** Minh chứng trực tiếp tại Vòng 1 lát `L5` (`r1_L5_T → r1_L5_K1 → r1_L5_K2`, cùng **75 hộp** không sửa ở cả 3 lượt): tưởng như đồng thuận 100%, nhưng khi chạy cổng `ket-qua/checks.py` trên dữ liệu LiDAR thật đã phát hiện **20 cờ**, gồm **5 hộp ma ego tại tâm `(0,0)`**, **1 hộp `Car` `#3298` lơ lửng `+0,462 m`** và **12 xe bị vật gần che 40–96% chưa bật `occluded`**. Toàn bộ các ca này chỉ được làm sạch ở Vòng 2 (`75 → 68` hộp, `20 → 2` cờ FP) nhờ kết hợp cổng QC tự động với kiểm chứng LiDAR/camera.
