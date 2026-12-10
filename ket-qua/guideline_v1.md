# Guideline Cuboid 3D v1 · Nhóm T12 (Day 24)

- **Phạm vi & tọa độ:** Gán cuboid chế độ **Shape** (không track, không nội suy, thẳng đứng $r_x = r_y = 0$) cho 5 lớp VF trong bán kính ngang $\sqrt{x^2 + y^2} \le 50\text{ m}$ theo tâm hộp. Trục $+x$ trái, $+y$ sau, $+z$ lên (m); `yaw` từ $+x$ ngược chiều kim đồng hồ (rad).
- **Chủ sở hữu:** `Derr` (Nhóm T12 · K5-L2). Bản v1 chỉ áp dụng các đề xuất `da_duyet` trong `cr_form.csv` (`DX-01`–`DX-04`); đề xuất `DX-05` bị `tu_choi` không áp dụng.
- **Cổng QC bắt buộc vòng 2:** Trước khi chuyền máy ở mỗi lượt (`T`, `K1`, `K2`), bắt buộc chạy `ket-qua/checks.py` (8 luật) và xử lý hết cờ thật hoặc ghi lý do giữ lại (vd. xe thật bị che sau hàng cây).

## 1. Năm lớp cố định & kích thước Bảng 4.3 (dung sai ±15%)

| Lớp | `l` (m) | `w` (m) | `h` (m) | Phạm vi phân lớp |
| --- | --- | --- | --- | --- |
| `Car` | 3.8–5.3 | 1.7–2.1 | 1.4–2.1 | Sedan, hatchback, SUV, MPV chở khách nhỏ |
| `Truck` | 2.0–16.0 | 1.5–2.6 | 0.8–4.1 | Xe tải nhẹ/nặng, bán tải thùng hở, van chở hàng (IVECO/Transit) |
| `Bus` | 10.0–18.5 | 2.5–3.1 | 3.0–3.5 | Xe buýt, xe khách thân dài |
| `Cyclist` | 1.6–3.5 | 0.5–1.5 | 1.4–2.0 | Người ngồi lái xe đạp/xe máy (1 hộp gộp) |
| `Pedestrian` | 0.3–0.9 | 0.3–0.9 | 0.9–1.95 | Người đi bộ, đứng hoặc dắt xe hai bánh |

## 2. Quy tắc đo được v1 (Rule ID)

- **`[R-T12-01]` Che khuất (`occluded`) *(cập nhật theo `DX-02`)*:** Khi có vật gần hơn chắn trước thân vật trên ảnh camera cùng góc nhìn với tỷ lệ hình chiếu bị che `≥ 20%` (hoặc ≥ 15–20% trên LiDAR/camera), bắt buộc bật `occluded = 1`; ngược lại `0`. Luôn giữ đủ kích thước ước lượng của vật, không co hộp theo phần lộ.
- **`[R-T12-02]` Thưa điểm, phạm vi & hộp ma *(giữ nguyên v0; `DX-05` bị `tu_choi`)*:** Trong ≤ 50 m, vật có ≥ 5 điểm LiDAR (hoặc < 5 điểm nhưng xác nhận rõ trên camera) phải có hộp (`E5 nang` nếu ≤ 30 m; `E5 chinh` nếu > 30–50 m). Cụm < 5 điểm hoặc toàn điểm nền/bụi cây **bắt buộc đối chiếu ảnh camera** trước khi xóa (`E6`); tuyệt đối không xóa tự động theo cờ `R_GROUND_GHOST` khi chưa mở camera.
- **`[R-T12-03]` Hướng đầu (`yaw`) *(cập nhật theo `DX-04`)*:** Mũi tên chỉ về đầu vật; mọi `Car`/`Truck`/`Bus`/`Cyclist` bắt buộc đối chiếu đèn hậu/kính lái trên camera và rà cờ `R_OPPOSING_FLOW` + `R_YAW_PCA` qua cổng QC trước khi chuyền. Đạt khi `|Δyaw| ≤ 30°` và **0 ca ngược đầu** (`|Δyaw| > 90°` = `E1 nang`; `30°–90°` = `E1 chinh`).
- **`[R-T12-04]` Đáy chạm đường (`z` đáy) *(cập nhật theo `DX-01`)*:** Trước khi lưu mọi hộp, bắt buộc kiểm bằng Side view và chạy cổng `R_DAY` để hạ/nâng nguyên hộp (giữ nguyên `h`) đạt mục tiêu tinh chỉnh `|z_đáy - z_mặt_đường| ≤ 0,20 m`. Ngưỡng ghi lỗi audit giữ nguyên `> 0,30 m` (`E2 chinh`) để so sánh cùng định nghĩa giữa vòng 1 và vòng 2.
- **`[R-T12-05]` Ranh giới Car / Truck / Bus & kích thước:** `l, w, h` thuộc Bảng 4.3 ± 15% và lệch `≤ 15%` vật thật (vượt ngưỡng = `E3 chinh`). Van chở hàng chuyên dụng (như IVECO), bán tải thùng hở, xe tải nhẹ/nặng vượt khung `Car` gán `Truck`; xe buýt thân dài (`l ≥ 10,0 m`, `h ≥ 3,0 m`) gán `Bus`. Nhầm lớp xe = `E4 chinh`.
- **`[R-T12-06]` Pedestrian / Cyclist & căn tâm *(cập nhật theo `DX-03`)*:** Người đi bộ hoặc dắt xe = `Pedestrian`; người ngồi lái xe hai bánh = `Cyclist` (nhầm = `E4 nang`). Bắt buộc kiểm tràn điểm ngoại vi bằng Top/Front view và cổng `R_CENTER_SHIFT`: không để trống một đầu hộp `≥ 0,35 m` khi điểm thân vật tràn qua cạnh đối diện; lệch tâm `> 0,30 m` (Gold: BEV-IoU ∈ `[0,50; 0,70)`) = `E7 chinh`.

## 3. Bảng mã lỗi (E1–E8) & quy ước audit vòng 2

- Giữ nguyên 8 mã lỗi `E1`–`E8` và mức mặc định như v0 để đồng nhất đơn vị so sánh vòng 1 ↔ vòng 2.
- Nhật ký vòng 2 (`audit_log_r2.csv`) thêm cột `co_bi_script_co` (`co`/`khong`). Cột `ghi_chu` ghi `[Rule ID] + số đo/camera`; ca thiếu bằng chứng ghi `[CHO_PHAN_XU]` (QC 5: `ambiguous_pending=yes`).

## 4. Changelog (v0 → v1)

| Mã đề xuất | Rule ID | Thay đổi đã duyệt | Căn cứ từ vòng 1 (`audit_log_r1.csv`) | Trạng thái / Người duyệt |
| --- | --- | --- | --- | --- |
| `DX-01` | `R-T12-04` | Bắt buộc kiểm Side view + cổng `R_DAY` trước khi lưu, siết mục tiêu tinh chỉnh đáy `≤ 0,20 m` (giữ ngưỡng audit `E2 > 0,30 m`). | `E2` cao nhất nhóm: 44/120 dòng (36,7%), vd. `s01f08 #4449`. | `da_duyet` · Nhóm T12 / Coach |
| `DX-02` | `R-T12-01` | Chuẩn hóa bật `occluded = 1` khi vật gần hơn chắn `≥ 20%` hình chiếu camera. | `E8` đứng thứ 2: 27/120 dòng (22,5%), vd. `s01f08 #4440`. | `da_duyet` · Nhóm T12 / Coach |
| `DX-03` | `R-T12-06` | Bắt buộc rà tràn điểm ngoại vi ở Top/Front view qua cổng `R_CENTER_SHIFT`. | `E7`: 15/120 dòng (12,5%), `R_CENTER_SHIFT` đạt recall 100%, vd. `s05f01 #4518`. | `da_duyet` · Nhóm T12 / Coach |
| `DX-04` | `R-T12-03` | Bắt buộc đối chiếu đèn hậu/kính lái trên camera + rà `R_OPPOSING_FLOW` / `R_YAW_PCA` trước khi chuyền. | `E1`: 10/120 dòng (8,3%), gồm 5 ca ngược đầu 180° nặng, vd. `s05f41 #4586`. | `da_duyet` · Nhóm T12 / Coach |
| `DX-05` | `R-T12-02` | *(Không áp dụng)* Giữ yêu cầu mở camera trước khi xóa cờ `R_GROUND_GHOST`. | `s05f37 #4566` là xe thật sau hàng cây (cờ nhầm của `R_GROUND_GHOST`). | `tu_choi` · Nhóm T12 |
