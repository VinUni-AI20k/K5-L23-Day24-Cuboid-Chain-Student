# Báo cáo điểm yếu v0 · Nhóm Day 24 (L1–L5)

Nguồn: `ket-qua/audit_log_r1.csv` (**58 dòng lỗi hợp lệ**, **36 lỗi tìm thấy sau lượt 3**; đối chiếu trực tiếp bằng `scripts/audit_report.py --schedule ket-qua/schedule.csv` → `ket-qua/audit_report_r1.json`, kết hợp báo cáo cá nhân `ket-qua/member_report_Trai_v0.md` và `bao-cao-Quang.md`).

- Phân bổ theo mã lỗi toàn nhóm (58 dòng): **34 `E8`** (58,6%), **8 `E6`** (13,8%), **6 `E3`** (10,3%), **4 `E2`** (6,9%), **4 `E7`** (6,9%), **1 `E1`** nặng (1,7%), **1 `E5`** nặng ≤ 30 m (1,7%).
- Phân bổ theo nguồn lỗi: **10 lỗi nguồn `T`** (17,2%) và **48 lỗi nguồn `PL`** kế thừa từ pre-label (82,8%), **0 ca gây thêm (`nguon_loi = K1`)**.

## Bảng 1 · Mã lỗi × tác giả (nguồn `T` theo `audit_report_r1.json`)

| Tác giả | Lát | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng nguồn `T` | Lỗi `PL` còn tồn trên lát |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dung | L1 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | **4** | 18 |
| Quang | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0 *(K1 xác nhận 0 lỗi; chưa có K2)* |
| Trai | L3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | **6** | 5 |
| Huong | L4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 25 |
| Hung | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0 *(20 cờ `checks.py` trên `r1_L5_T.csv`)* |
| **Tổng** | **L1–L5** | **0** | **2** | **2** | **0** | **0** | **0** | **2** | **4** | **10** | **48** |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (`K1` bỏ, `K2` mới bắt) và Gây thêm

| Người kiểm (`K1`) | Lát kiểm `K1` | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi = K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Quang | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | **8** | 0 |
| Trai | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(chưa có K2 L2)* | 0 |
| Huong | L3 | 0 | 1 | 1 | 0 | 0 | 2 | 0 | 0 | **4** | 0 |
| Hung | L4 | 0 | 2 | 0 | 0 | 1 | 2 | 0 | 19 | **24** | 0 |
| Dung | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K2 giữ nguyên K1)* | 0 |
| **Tổng** | **L1–L5** | **0** | **3** | **1** | **0** | **1** | **4** | **0** | **27** | **36** | **0** |

## Mỗi người một điểm yếu, một hành động (Khóa mốc & mục tiêu Vòng 2 · cơ sở 7 điểm cải thiện)

| Thành viên | Điểm yếu Vòng 1 (có tử/mẫu & đơn vị) | Hành động đo được ở Vòng 2 | Chỉ số kiểm tra & mục tiêu Vòng 2 (khác mốc cũ) |
| --- | --- | --- | --- |
| Dung | Bản `r1_L1_T.csv` có **14 lỗi K1 bắt / 101 hộp** (`1,39 lỗi/10 hộp`), gồm `4` lỗi nguồn `T` (`1 E2`, `1 E3`, `2 E7`) và `10` lỗi `PL` (có `1 E1` ngược đầu `174,8°`, `4 E3`, `3 E6`, `2 E7`). | Kiểm camera hướng đầu mọi xe, căn tâm & chiều cao ở view Top/Side (`[DX-QUANG-03]`) và chạy `checks.py` trước khi Save. | Giảm lỗi trên `r2_L1_T.csv` từ `1,39` xuống **`<= 0,70 lỗi/10 hộp`** (giảm ≥ 50%) và **`0` lỗi `E1` ngược đầu**. |
| Quang | Khi kiểm `K1` ở `L1`, bỏ lọt **8 lỗi `E8` (`occluded`) / 98 hộp** (`0,82 lỗi/10 hộp`) để `K2` Trại bắt sau. | Áp dụng `[DX-QUANG-02]` rà riêng cờ `occluded` trên camera cho xe sau vật che/lan can và chạy `checks.py` (`R_OCCLUDED`) trước khi chuyền. | Giảm lỗi `E8` bỏ lọt khi kiểm `K1` (ở `L5`) từ `0,82` xuống **`<= 0,40 lỗi/10 hộp`** (giảm ≥ 50%). |
| Trai | Bản `r1_L3_T.csv` (phạm vi `<= 50 m`, 62 hộp) có **6 lỗi `E8` / 62 hộp** (**`9,68%`**, gồm `4 T + 2 PL`) do K1 Hương ghi nhận, kèm `2` lỗi hình học `Bus` (`1 E2`, `1 E3`). | Rà từng hộp bằng camera và LiDAR cho cả trường hợp bật/tắt `occluded`, kiểm đáy & nóc `Bus` ở Side/Front (`[DX-QUANG-03]`) và chạy `checks.py` trước khi Save. | Giảm tỷ lệ hộp lỗi `E8` trên `r2_L3_T.csv` (`<= 50 m`) từ `9,68%` xuống **`<= 4,84%`** (giảm ≥ 50%, đúng chỉ số đề xuất trong `member_report_Trai_v0.md`). |
| Huong | Khi kiểm `K1` ở `L3`, bỏ lọt **4 lỗi / 63 hộp** (`0,63 lỗi/10 hộp`: `2 E6` hộp ma, `1 E2`, `1 E3` trên `Bus`); đồng thời trên `L4` còn `25` lỗi `PL` (`19 E8`, `2 E2`, `3 E6`, `1 E5` nặng ≤ 30 m). | Quét đủ 3 góc LiDAR + camera theo `[DX-QUANG-01]` & `[DX-QUANG-03]`, soi riêng vật thiếu trong 30 m (`E5`) và chạy `checks.py` trước khi chuyền. | Giảm lỗi bỏ lọt khi kiểm `K1` (ở `L2`) từ `0,63` xuống **`<= 0,30 lỗi/10 hộp`** (giảm ≥ 50%) và **`0` lỗi `E5` nặng** trên `L4`. |
| Hung | Khi kiểm `K1` ở `L4`, bỏ lọt **24 lỗi / 85 hộp** (`2,82 lỗi/10 hộp`: `19 E8`, `2 E2`, `2 E6`, `1 E5` nặng); đồng thời bản `r1_L5_T.csv` còn **20 cờ `checks.py` / 75 hộp** (`2,67 cờ/10 hộp`, gồm 5 hộp ego tại tâm `(0,0)`). | Xóa 100% hộp ego tại `(0,0)`, chạy cổng QC `checks.py` trước mọi lượt Save/chuyền máy, rà `occluded` theo `[DX-QUANG-02]` và quét kỹ vật thiếu ≤ 30 m trên camera. | Giảm lỗi bỏ lọt khi kiểm `K1` (ở `L3`) từ `2,82` xuống **`<= 1,00 lỗi/10 hộp`** (giảm ≥ 65%) và giảm cờ `E2` + hộp ego trên `L5` từ `6 cờ E2` (5 hộp ego) xuống **`<= 2 cờ E2`, `0 hộp ego`**. |

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc đã gửi (`ket-qua/cr_form.csv`)

| Mã lỗi | Số lần (trên 58 dòng) | Quy tắc liên quan | Mã đề xuất đổi quy tắc (CR) |
| --- | ---: | --- | --- |
| `E8` (sai thuộc tính che khuất `occluded`) | **34** (58,6%) | `[R-NHOM-01]` Che khuất | **`DX-QUANG-02`** *(đã duyệt)* |
| `E6` (hộp ma / không có vật thật) | **8** (13,8%) | `[R-NHOM-07]` Kiểm trước khi lưu | **`DX-QUANG-01`** *(đã duyệt)* |
| `E2` & `E3` (lệch đáy `z` & kích thước) | **10** (4 `E2` + 6 `E3`, 17,2%) | `[R-NHOM-04]` Đáy & `[R-NHOM-06]` Độ khít | **`DX-QUANG-03`** *(đã duyệt)* |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện chất lượng dây chuyền gán nhãn, **không dùng để xếp hạng thành viên**.
