# Báo cáo đối chiếu Gold ẩn (T8) · Nhóm T12

- **Đầu mối ghi nhận:** `PDManh23` (phối hợp cùng `viewer1102` và `rifujin123`)
- **Bộ snapshot v1 đã khóa (dùng chung cho QC 5 và đối chiếu Gold):**
  - `ket-qua/snapshots/r2_L1_K2.csv` (80 cuboid · `quangts2531`)
  - `ket-qua/snapshots/r2_L2_K2.csv` (66 cuboid · `rifujin123`)
  - `ket-qua/snapshots/r2_L3_K2.csv` (55 cuboid · `Derr`)
  - `ket-qua/snapshots/r2_L4_K2.csv` (94 cuboid · `viewer1102`)
  - `ket-qua/snapshots/r2_L5_K2.csv` (92 cuboid · `PDManh23`)
  - **Tổng bộ v1:** `387` cuboid trên `30` frame (so với `395` cuboid pre-label `r0`).

## 1. Bảng số liệu đối chiếu Gold do Coach chiếu (phút 200)

> *Ghi chú tuân thủ `RULES.md` & `SUBMISSION.md`: Gold của Coach không nằm trong repo học viên; các ô `[Chờ Coach chiếu T8]` điền trực tiếp số từ bảng Coach công bố khi mở Gold.*

| Chỉ số chấm Gold (Rubric 23 điểm) | Kết quả bộ v1 (nhóm T12) | Ngưỡng mục tiêu rubric |
| --- | --- | --- |
| F1 lớp `Car` (BEV-IoU ≥ 0,50) | `[Chờ Coach chiếu T8]` | ≥ 0,85 |
| F1 lớp `Truck` (BEV-IoU ≥ 0,50) | `[Chờ Coach chiếu T8]` | ≥ 0,85 |
| F1 lớp `Bus` (BEV-IoU ≥ 0,50) | `[Chờ Coach chiếu T8]` | ≥ 0,85 |
| F1 lớp `Cyclist` (BEV-IoU ≥ 0,50) | `[Chờ Coach chiếu T8]` | ≥ 0,85 |
| F1 lớp `Pedestrian` (BEV-IoU ≥ 0,50) | `[Chờ Coach chiếu T8]` | ≥ 0,85 |
| **F1 có trọng số (theo số hộp Gold từng lớp)** | `[Chờ Coach chiếu T8]` | ≥ 0,85 (15/15 điểm) |
| Số ca ngược đầu (`|Δyaw| > 90°`) | `[Chờ Coach chiếu T8]` | 0 ca (4/4 điểm) |
| Sai số đáy trung bình (m) | `[Chờ Coach chiếu T8]` | ≤ 0,20 m (2/2 điểm) |
| Sai số kích thước trung bình (%) | `[Chờ Coach chiếu T8]` | ≤ 15% (2/2 điểm) |
| Chuyển tiếp K1/K2 (bắt thật / gây thêm / bỏ lọt) | `[Chờ Coach chiếu T8]` | Đối chiếu từ `r2_*_T → K1 → K2` |

## 2. Số liệu nội bộ chuẩn bị trước khi mở Gold (từ snapshot thật & audit)

- **Công sửa pre-label `r0 → v0` (`scripts/prelabel.py cost`):**
  - `L1`: chi phí sửa `11,5` / vẽ từ đầu `80` (tiết kiệm **85,6%**)
  - `L2`: chi phí sửa `15,1` / vẽ từ đầu `66` (tiết kiệm **77,1%**)
  - `L3`: chi phí sửa `10,4` / vẽ từ đầu `55` (tiết kiệm **81,1%**)
  - `L4`: chi phí sửa `14,2` / vẽ từ đầu `94` (tiết kiệm **84,9%**)
  - `L5`: chi phí sửa `15,3` / vẽ từ đầu `92` (tiết kiệm **83,4%**)
  - **Toàn nhóm:** tổng chi phí sửa `66,5` so với vẽ tay `387` hộp → tiết kiệm **82,8%** công sức.
- **Độ khớp hình học nội bộ trên LiDAR ở bộ v1 (`r2_*_K2.csv`):**
  - 100% hộp đã hạ/nâng theo `DX-01` (`|z_đáy - z_mặt_đường| ≤ 0,15 m` đối với mọi hộp có đủ ≥ 12 điểm mặt đất xung quanh).
  - Đã xử lý toàn bộ 5 ca ngược đầu 180° ở vòng 1 + 1 ca xe buýt ngược đầu (`L2 s05f41 #4831`) do cổng `R_OPPOSING_FLOW` bắt ở vòng 2.

## 3. Ba nhận xét có số liệu về quy trình & bài học chất lượng

1. **Lỗi còn rủi ro / đã xử lý mạnh nhất sau v1:** Sai đáy `E2` chiếm 44/120 (36,7%) lỗi vòng 1 và sai thuộc tính che khuất `E8` chiếm 27/120 (22,5%) do PointPillars dùng mặt đất cố định (`ground_mode=fixed`) và đặt mặc định `occluded=0`. Nhờ áp dụng `DX-01` và `DX-02` kèm cổng QC `checks.py`, tổng lỗi vòng 2 giảm mạnh so với vòng 1 (chi tiết trong `member_report_v1.md`).
2. **Thao tác kiểm có thể gây thêm lỗi (`nguon_loi = K1`) và cách phòng tránh:** Ở vòng 1 phần L1 (`s01f08 #4437`), K1 (`rifujin123`) đã kéo nâng hộp cao hơn mặt đường `+0,42 m` so với `r1_L1_T.csv` (K2 `Derr` bắt lại ở lượt 3). Cách phòng tránh: luôn chạy `ket-qua/checks.py` làm cổng QC ngay sau mỗi lần sửa trước khi xuất snapshot và không kéo cạnh đáy làm thay đổi chiều cao `h`.
3. **Điểm pre-label sai dễ bị cả dây chuyền giữ nguyên (đồng thuận ≠ đúng):** PointPillars (huấn luyện trên KITTI) không có lớp `Truck`/`Bus` gốc nên bỏ sót 5 xe buýt/xe tải trong 30 m (vd. `Bus` 6,3 m ở `s05f41`, `Bus` 8,2 m ở `s02f00`, `Truck` 26,7 m ở `s04f36`) và gắn nhầm 10 `Truck`/`Cyclist` thành `Car`, đồng thời tạo 13 hộp ma trên bụi cây/dải phân cách. Nếu chỉ nhìn LiDAR không mở ảnh camera, cả ba lượt có thể đồng thuận giữ nguyên lỗi pre-label. *(Sau khi Coach mở Gold, bổ sung thêm 1 ca cụ thể mà Gold chỉ ra cả 3 lượt cùng giữ sai.)*
