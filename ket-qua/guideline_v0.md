# Guideline Cuboid 3D v0 · Nhóm T12 (Day 24)

- **Phạm vi & tọa độ:** Gán cuboid chế độ **Shape** (không track, không nội suy, thẳng đứng $r_x = r_y = 0$) cho 5 lớp VF trong bán kính ngang $\sqrt{x^2 + y^2} \le 50\text{ m}$ theo tâm hộp. Trục $+x$ trái, $+y$ sau, $+z$ lên (m); `yaw` từ $+x$ ngược chiều kim đồng hồ (rad).
- **Chủ sở hữu:** `Derr` (Nhóm T12 · K5-L2). Mọi sửa đổi v0 → v1 phải qua `cr_form.csv` và chỉ áp dụng khi `trang_thai = da_duyet`.

## 1. Năm lớp cố định & kích thước Bảng 4.3 (dung sai ±15%)

| Lớp | `l` (m) | `w` (m) | `h` (m) | Phạm vi phân lớp |
| --- | --- | --- | --- | --- |
| `Car` | 3.8–5.3 | 1.7–2.1 | 1.4–2.1 | Sedan, hatchback, SUV, MPV chở khách nhỏ |
| `Truck` | 2.0–16.0 | 1.5–2.6 | 0.8–4.1 | Xe tải nhẹ/nặng, bán tải thùng hở, van chở hàng |
| `Bus` | 10.0–18.5 | 2.5–3.1 | 3.0–3.5 | Xe buýt, xe khách thân dài |
| `Cyclist` | 1.6–3.5 | 0.5–1.5 | 1.4–2.0 | Người ngồi lái xe đạp/xe máy (1 hộp gộp) |
| `Pedestrian` | 0.3–0.9 | 0.3–0.9 | 0.9–1.95 | Người đi bộ, đứng hoặc dắt xe hai bánh |

## 2. Quy tắc đo được (Rule ID)

- **`[R-T12-01]` Che khuất (`occluded`):** Đặt `occluded = 1` khi ≥ 15–20% thân vật bị che trên camera/LiDAR; ngược lại `0`. Giữ đủ kích thước ước lượng của vật, không co hộp theo phần lộ.
- **`[R-T12-02]` Thưa điểm & phạm vi:** Trong ≤ 50 m, vật có ≥ 5 điểm LiDAR (hoặc < 5 điểm nhưng xác nhận rõ trên camera) phải có hộp (`E5 nang` nếu ≤ 30 m; `E5 chinh` nếu > 30–50 m). Cụm < 5 điểm không thấy vật thật trên camera (nền/tường/cây) → xóa (`E6`).
- **`[R-T12-03]` Hướng đầu (`yaw`):** Mũi tên chỉ về đầu vật, đối chiếu camera (đèn trước/hậu, kính lái); xe đỗ lấy theo đầu xe. Đạt khi `|Δyaw| ≤ 30°`; lệch `30°–90°` = `E1 chinh`; lệch `> 90°` = `E1 nang` (ngược đầu).
- **`[R-T12-04]` Đáy chạm đường (`z` đáy):** Kiểm bằng Side view; đáy hộp ($z - h/2$) hở hoặc chìm `≤ 0,30 m` so với mặt đất (ưu tiên `≤ 0,20 m`). Lệch `> 0,30 m` = `E2 chinh`. Dời nguyên hộp khi chỉnh để giữ nguyên `h`.
- **`[R-T12-05]` Ranh giới Car / Truck / Bus & kích thước:** `l, w, h` thuộc Bảng 4.3 ± 15% và lệch `≤ 15%` vật thật (vượt ngưỡng = `E3 chinh`). Bán tải thùng hở, van chở hàng hoặc xe vượt khung `Car` (`l > 5,3 m`, `w > 2,1 m` hoặc `h > 2,1 m`) gán `Truck`; xe khách `l ≥ 10,0 m`, `h ≥ 3,0 m` gán `Bus`. Nhầm lớp xe = `E4 chinh`.
- **`[R-T12-06]` Pedestrian / Cyclist & căn tâm:** Người đi bộ hoặc dắt xe (chân chạm đất) = `Pedestrian`; người ngồi lái xe hai bánh = `Cyclist` (nhầm hai lớp = `E4 nang`). Lệch tâm cụm điểm `> 0,30 m` ở Top/Front view (hoặc BEV-IoU ∈ `[0,50; 0,70)` theo Gold) = `E7 chinh`.

## 3. Bảng mã lỗi (E1–E8)

| Mã | Lỗi | Tiêu chí nhận ra | Mức |
| --- | --- | --- | --- |
| `E1` | Sai hướng | `|Δyaw| > 90°` (ngược đầu) = `nang`; `30° < |Δyaw| ≤ 90°` = `chinh` | `nang`/`chinh` |
| `E2` | Sai đáy z | Đáy hộp hở hoặc chìm `> 0,30 m` so với mặt đường ở Side view | `chinh` |
| `E3` | Sai kích thước | `l, w, h` lệch `> 15%` so với vật hoặc ngoài Bảng 4.3 ± 15% | `chinh` |
| `E4` | Sai lớp | `Pedestrian ↔ Cyclist` = `nang`; nhầm lớp `Car/Truck/Bus` = `chinh` | `nang`/`chinh` |
| `E5` | Thiếu vật | Vật đạt `[R-T12-02]` chưa có hộp (`≤ 30 m`: `nang`; `> 30–50 m`: `chinh`) | `nang`/`chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (nền/tường/cây, thưa điểm) hoặc hộp trùng | `chinh` |
| `E7` | Lệch tâm | Tâm lệch rõ cụm điểm `> 0,30 m` (Gold: BEV-IoU ∈ `[0,50; 0,70)`) | `chinh` |
| `E8` | Sai che khuất | `occluded` trái ngưỡng 15–20% tại `[R-T12-01]` | `nhe` |

## 4. Quy ước nhật ký kiểm (audit) & ca mơ hồ

- **Cột chuẩn:** `round` (`1`/`2`), `lat` (`L1`–`L5`), `frame` (`sSSfII`), `box_id` (ID snapshot trước lượt kiểm; để trống nếu `E5`), `luot` (`2`=K1, `3`=K2), `muc` (`nang`/`chinh`/`nhe`), `da_sua` (`co`/`khong`), `nguon_loi` (`T`/`K1`/`PL`). Vòng 2 thêm `co_bi_script_co` (`co`/`khong`).
- **Bằng chứng (`ghi_chu`):** Ghi `[Rule ID] + số đo/view` (vd: `[R-T12-04] đáy hở 0,45 m ở Side view`). Mục tiêu ≥ 90% dòng audit đủ mã lỗi, mức và bằng chứng.
- **Ca mơ hồ:** Không sửa luật bằng miệng. Khi LiDAR + camera thiếu bằng chứng, ghi `[CHO_PHAN_XU]` + dấu hiệu quan sát (QC 5: `ambiguous_pending=yes`) và gửi `Derr` tổng hợp vào `cr_form.csv` để nhóm/Coach phân xử.
