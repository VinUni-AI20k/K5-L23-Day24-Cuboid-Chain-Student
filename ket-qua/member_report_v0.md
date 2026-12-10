# Báo cáo điểm yếu v0 · Nhóm Day 24 (L1–L5)

Nguồn: `ket-qua/audit_log_r1.csv` (**67 dòng lỗi hợp lệ**, **45 lỗi tìm thấy sau lượt 3**; đối chiếu trực tiếp bằng `scripts/audit_report.py --schedule ket-qua/schedule.csv` → `ket-qua/audit_report_r1.json`, kết hợp báo cáo cá nhân `member_report_Trai_v0.md`, `member_report_Quang_v0.md`, `member_report_Huong_v0.md` và đối chiếu snapshot `L2_K2_9_hop_bo_sung.csv`).

- Phân bổ theo mã lỗi toàn nhóm (67 dòng): **33 `E8`** (49,3%), **10 `E5`** (14,9% — gồm `4` nặng ≤ 30 m và `6` chính 30–50 m), **9 `E6`** (13,4%), **6 `E3`** (9,0%), **4 `E2`** (6,0%), **4 `E7`** (6,0%), **1 `E1`** nặng (1,5%).
- Phân bổ theo nguồn lỗi: **19 lỗi nguồn `T`** (28,4%) và **48 lỗi nguồn `PL`** kế thừa từ pre-label (71,6%), **0 ca gây thêm (`nguon_loi = K1`)**.

## Xác nhận kiểm tra đủ 10 lượt kiểm Vòng 1 (đặc biệt 4 lượt `L2 K1`, `L2 K2`, `L5 K1`, `L5 K2`)

| Lượt kiểm | Người kiểm | Trạng thái & bằng chứng đối chiếu snapshot / báo cáo | Số dòng trong `audit_log_r1.csv` |
| --- | --- | --- | ---: |
| `L2 K1` | Trai | `r1_L2_T` (46 hộp) → `r1_L2_K1` (46 hộp), **0 khác biệt**. Trại xác nhận **0 lỗi** trong `audit_r1_Trai.md` và `review_notes_r1.md`. | **0** *(xác nhận 0 lỗi)* |
| `L2 K2` | Huong | `r1_L2_K1` (46 hộp) → `r1_L2_K2` (**55 hộp**, thêm **+9 hộp `E5`** ID `5006–5014`, 25–88 điểm LiDAR/hộp, trong 50 m; đối chiếu `L2_K2_9_hop_bo_sung.csv` và `member_report_Huong_v0.md`). **Đã bổ sung đủ 9 dòng vào `audit_log_r1.csv`.** | **9** *(3 nặng ≤ 30 m, 6 chính)* |
| `L5 K1` | Dung | `r1_L5_T` (75 hộp) → `r1_L5_K1` (75 hộp), **0 khác biệt** (`git diff` trống). Dũng kiểm trực tiếp, xác nhận **0 lỗi** trong `audit_r1_Dung.csv`. | **0** *(xác nhận 0 lỗi)* |
| `L5 K2` | Quang | `r1_L5_K1` (75 hộp) → `r1_L5_K2` (75 hộp), **0 khác biệt**. Quang xác nhận giữ nguyên 75 hộp, **0 lỗi** trong `member_report_Quang_v0.md`. | **0** *(xác nhận 0 lỗi)* |

## Bảng 1 · Mã lỗi × tác giả (nguồn `T` theo `audit_report_r1.json`)

| Tác giả | Lát | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng nguồn `T` | Lỗi `PL` còn tồn trên lát |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dung | L1 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | **4** | 18 |
| Quang | L2 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | **9** | 0 *(tác giả gán thủ công)* |
| Trai | L3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | **6** | 5 |
| Huong | L4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 25 |
| Hung | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0 *(20 cờ `checks.py` trên `r1_L5_T.csv`)* |
| **Tổng** | **L1–L5** | **0** | **2** | **2** | **0** | **9** | **0** | **2** | **4** | **19** | **48** |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (`K1` bỏ, `K2` mới bắt) và Gây thêm

| Người kiểm (`K1`) | Lát kiểm `K1` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Quang | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | **8** | 0 |
| Trai | L2 | 0 | 0 | 0 | 0 | 9 | 0 | 0 | 0 | **9** | 0 |
| Huong | L3 | 0 | 1 | 1 | 0 | 0 | 2 | 0 | 0 | **4** | 0 |
| Hung | L4 | 0 | 2 | 0 | 0 | 1 | 2 | 0 | 19 | **24** | 0 |
| Dung | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K2 xác nhận 0 lỗi)* | 0 |
| **Tổng** | **L1–L5** | **0** | **3** | **1** | **0** | **10** | **4** | **0** | **27** | **45** | **0** |

## Mỗi người một điểm yếu, một hành động (Khóa mốc & mục tiêu Vòng 2 · cơ sở 7 điểm cải thiện)

| Thành viên | Điểm yếu Vòng 1 (có tử/mẫu & đơn vị) | Hành động đo được ở Vòng 2 | Chỉ số kiểm tra & mục tiêu Vòng 2 (khác mốc cũ) |
| --- | --- | --- | --- |
| Dung | Bản `r1_L1_T.csv` có **14 lỗi K1 bắt / 101 hộp** (`1,39 lỗi/10 hộp`), gồm `4` lỗi nguồn `T` (`1 E2`, `1 E3`, `2 E7`) và `10` lỗi `PL` (có `1 E1` ngược đầu `174,8°`, `4 E3`, `3 E6`, `2 E7`). | Kiểm camera hướng đầu mọi xe, căn tâm & chiều cao ở view Top/Side (`[DX-QUANG-03]`) và chạy `checks.py` trước khi Save. | Giảm lỗi trên `r2_L1_T.csv` từ `1,39` xuống **`<= 0,70 lỗi/10 hộp`** (giảm ≥ 50%) và **`0` lỗi `E1` ngược đầu**. |
| Quang | Khi kiểm `K1` ở `L1`, bỏ lọt **8 hộp `E8` / 97 hộp** trong 50 m (**`8,25%`**) để `K2` Trại bắt sau; đồng thời trên `L2` còn **9 hộp `E5`** (3 nặng ≤ 30 m) do `K2` Hương bổ sung. | Áp dụng `[DX-QUANG-02]` rà riêng cờ `occluded` trên camera cho xe sau vật che/lan can, quét kỹ vật thiếu ≤ 50 m và chạy `checks.py` trước khi chuyền. | Giảm tỷ lệ `E8` bỏ lọt khi kiểm `K1` (ở `L5`) từ `8,25%` xuống **`<= 4,12%`** (giảm ≥ 50%, đúng chỉ số `member_report_Quang_v0.md`). |
| Trai | Bản `r1_L3_T.csv` (phạm vi `<= 50 m`, 62 hộp) có **6 lỗi `E8` / 62 hộp** (**`9,68%`**, gồm `4 T + 2 PL`) do K1 Hương ghi nhận; khi kiểm `K1` ở `L2` cũng bỏ lọt **9 hộp `E5`** (3 nặng ≤ 30 m) để `K2` Hương thêm. | Rà từng hộp bằng camera và LiDAR cho cả bật/tắt `occluded`, quét khung hình tìm vật thiếu ≤ 50 m, kiểm đáy & nóc `Bus` (`[DX-QUANG-03]`) và chạy `checks.py` trước khi Save. | Giảm tỷ lệ hộp lỗi `E8` trên `r2_L3_T.csv` (`<= 50 m`) từ `9,68%` xuống **`<= 4,84%`** (giảm ≥ 50%, đúng chỉ số `member_report_Trai_v0.md`). |
| Huong | Khi kiểm `K1` ở `L3`, bỏ lọt **4 lỗi / 63 hộp** (`0,63 lỗi/10 hộp`: `2 E6` hộp ma, `1 E2`, `1 E3` trên `Bus`); đồng thời trên `L4` còn `25` lỗi `PL` (`19 E8`, `2 E2`, `3 E6`, `1 E5` nặng ≤ 30 m). | Quét đủ 3 góc LiDAR + camera theo `[DX-QUANG-01]` & `[DX-QUANG-03]`, soi riêng vật thiếu trong 30 m (`E5`) và chạy `checks.py` trước khi chuyền. | Giảm lỗi bỏ lọt khi kiểm `K1` (ở `L2`) từ `0,63` xuống **`<= 0,30 lỗi/10 hộp`** (giảm ≥ 50%) và **`0` lỗi `E5` nặng** trên `L4` (đúng `member_report_Huong_v0.md`). |
| Hung | Khi kiểm `K1` ở `L4`, bỏ lọt **24 lỗi / 85 hộp** (`2,82 lỗi/10 hộp`: `19 E8`, `2 E2`, `2 E6`, `1 E5` nặng); đồng thời bản `r1_L5_T.csv` còn **20 cờ `checks.py` / 75 hộp** (`2,67 cờ/10 hộp`, gồm 5 hộp ego tại tâm `(0,0)`). | Xóa 100% hộp ego tại `(0,0)`, chạy cổng QC `checks.py` trước mọi lượt Save/chuyền máy, rà `occluded` theo `[DX-QUANG-02]` và quét kỹ vật thiếu ≤ 30 m trên camera. | Giảm lỗi bỏ lọt khi kiểm `K1` (ở `L3`) từ `2,82` xuống **`<= 1,00 lỗi/10 hộp`** (giảm ≥ 65%) và giảm cờ `E2` + hộp ego trên `L5` từ `6 cờ E2` (5 hộp ego) xuống **`<= 2 cờ E2`, `0 hộp ego`**. |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần (trên 67 dòng) | Quy tắc liên quan | Mã đề xuất đổi quy tắc (CR) |
| --- | ---: | --- | --- |
| `E8` (sai thuộc tính che khuất `occluded`) | **33** (49,3%) | `[R-NHOM-01]` Che khuất | **`DX-QUANG-02`** *(đã duyệt)* |
| `E5` (thiếu vật trong 50 m) | **10** (14,9%) | `[R-NHOM-02]` & `[R-NHOM-07]` Quét vật thiếu | Bổ sung bước quét camera/LiDAR mỗi frame ở Vòng 2 |
| `E6` (hộp ma / không có vật thật) | **9** (13,4%) | `[R-NHOM-07]` Kiểm trước khi lưu | **`DX-QUANG-01`** *(đã duyệt)* |
| `E2` & `E3` (lệch đáy `z` & kích thước) | **10** (4 `E2` + 6 `E3`, 14,9%) | `[R-NHOM-04]` Đáy & `[R-NHOM-06]` Độ khít | **`DX-QUANG-03`** *(đã duyệt)* |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện chất lượng dây chuyền gán nhãn, **không dùng để xếp hạng thành viên**.
