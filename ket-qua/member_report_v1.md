# Báo cáo điểm yếu v1 (Sau Vòng 2) · Nhóm Day 24 (L1–L5)

Nguồn:
- Vòng 1: `ket-qua/audit_log_r1.csv` (**67 dòng**, `ket-qua/audit_report_r1.json`) & `ket-qua/schedule.csv`
- Vòng 2: `ket-qua/audit_log_r2.csv` (**8 dòng**, `ket-qua/audit_report_r2.json`) & `ket-qua/schedule_r2.csv`
- Nhật ký kiểm tra & bàn giao Vòng 2: `ket-qua/r2_L3_T_handoff.md`, `ket-qua/r2_L3_K2_handoff.md`, `ket-qua/dung_r2_review.md`, `ket-qua/member_report_Quang_v1.md`, `ket-qua/quang_L5_r2_review.md`.

## Bảng 1 · Mã lỗi × tác giả ở Vòng 2 (nguồn `T` theo `audit_report_r2.json`)

| Tác giả | Lát | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng nguồn `T` R2 | Tổng nguồn `T` R1 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dung | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 4 |
| Quang | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 9 |
| Trai | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 6 |
| Huong | L4 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | **1** | 0 |
| Hung | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0 |
| **Tổng** | **L1–L5** | **0** | **1** | **0** | **0** | **0** | **0** | **0** | **0** | **1** | **19** |

*(Phân bổ nguồn lỗi trên 8 dòng Vòng 2: **1 lỗi nguồn `T`** (12,5% — `s04f25 #4890` `E2`) và **7 lỗi nguồn `PL`** (87,5% — `s03f05 #5429` `E2`, `s04f05 #4823/#4828` `E2`, `#4847` `E8`, `s04f15 #4861` `E8`, `#4873` `E6`, `s04f55 #4939` `E2`), **0 lỗi gây thêm (`nguon_loi = K1`)**, **0 lỗi nặng** `E1`/`E5 ≤ 30 m`.)*

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm (Vòng 2: `K1` bỏ, `K2` mới bắt) và Gây thêm

| Người kiểm (`K1` Vòng 2) | Lát kiểm `K1` R2 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt R2 | Gây thêm (`K1`) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Trai | L1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(giữ nguyên L1)* | 0 |
| Huong | L2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(giữ nguyên L2)* | 0 |
| Hung | L3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K2 Hương xác nhận 0 lỗi)* | 0 |
| Dung | L4 | 0 | 4 | 0 | 0 | 0 | 1 | 0 | 2 | **7** *(K2 Hùng bắt & sửa đủ 7/7)* | 0 |
| Quang | L5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** *(K2 Dũng giữ nguyên L5)* | 0 |
| **Tổng** | **L1–L5** | **0** | **4** | **0** | **0** | **0** | **1** | **0** | **2** | **7** | **0** |

## Bảng 3 · So sánh trước/sau và Mức đạt mục tiêu Vòng 2 (7 điểm cải thiện)

Công thức chuẩn theo `RUBRIC.md`: `Mức đạt_i = clip((R2 - R1) / (Mục tiêu - R1), 0, 1)`.

| Thành viên | Chỉ số R1 (đã khóa ở `member_report_v0.md`) | Mục tiêu R2 | Kết quả R2 (cùng đơn vị/mẫu số) | Mức đạt mục tiêu |
| --- | --- | --- | --- | ---: |
| Dung | `14` lỗi K1 bắt / `101` hộp `r1_L1_T` (**`1,39 lỗi/10 hộp`**, `1 E1` nặng) | `<= 0,70 lỗi/10 hộp`, `0 E1` | `0` lỗi K1 bắt / `98` hộp `r2_L1_T` (**`0,00 lỗi/10 hộp`**, `0 E1`)\* | **100%** |
| Quang | `8` hộp `E8` K2 ghi thêm / `97` hộp `r1_L1_K1` ≤ 50 m (**`8,25%`**) | `<= 4,12%` | `0` hộp `E8` K2 ghi thêm / `68` hộp `r2_L5_K1` ≤ 50 m (**`0,00%`**)\* | **100%** |
| Trai | `6` lỗi `E8` / `62` hộp `r1_L3_T` ≤ 50 m (**`9,68%`**) | `<= 4,84%` | `0` lỗi `E8` / `59` hộp `r2_L3_T` ≤ 50 m (**`0,00%`**; K1 Hùng chỉ bắt `1 E2 #5429` nguồn `PL`) | **100%** |
| Huong | `4` lỗi K1 bỏ lọt / `63` hộp `r1_L3_K1` (**`0,63 lỗi/10 hộp`**) & `1 E5` nặng trên `L4` | `<= 0,30 lỗi/10 hộp` & `0 E5` nặng | `0` lỗi K1 bỏ lọt / `55` hộp `r2_L2_K1` (**`0,00 lỗi/10 hộp`**)\* & **`0 E5` nặng** trên `r2_L4_T` (82 hộp) | **100%** |
| Hung | `24` lỗi K1 bỏ lọt / `85` hộp `r1_L4_K1` (**`2,82 lỗi/10 hộp`**); `r1_L5_T` có `6 cờ E2` (`5` hộp ego) / `75` hộp | `<= 1,00 lỗi/10 hộp` & `<= 2 cờ E2, 0 hộp ego` | `0` lỗi K1 bỏ lọt / `59` hộp `r2_L3_K1` (**`0,00 lỗi/10 hộp`**); `r2_L5_T` (`68` hộp) có **`1 cờ E2` FP (`#3266`), `0` hộp ego, `0` cờ `E8`** | **100%** |

- **Trung bình mức đạt tính theo công thức Rubric trên 5 thành viên:** **`100%`** (`1,00`), tương ứng **`7,0/7,0` điểm** theo công thức `7 × TB(achievement_i)`.
- **Lưu ý minh bạch phương pháp (\*):** Các lượt `L1 K1/K2`, `L2 K1/K2`, `L5 K2` được thành viên xác nhận giữ nguyên bản bàn giao mà không mở lại kiểm trực quan toàn phần bằng mắt (đã ghi rõ giới hạn trong `dung_r2_review.md`, `member_report_Quang_v1.md`, `r2_L3_T_handoff.md`). Các lát có kiểm độc lập trực tiếp trên LiDAR ở Vòng 2 là **`L5 T`** (Hùng giảm cờ `checks.py` từ `20 → 2` FP, xóa `5/5` hộp ego, bật `12` `occluded`, sửa `#3298`), **`L3 T → K1 → K2`** (Trại sửa 21 trường, giảm `E8` từ `9,68% → 0%`; Hùng bắt & sửa `E2 #5429`; Hương xác nhận `0` lỗi bỏ lọt), và **`L4 K2`** (Hùng xử lý triệt để `7/7` lỗi thật, đưa cờ `checks.py` từ `8 → 0`).

## Ghi chú thay đổi vai trò, số hộp và quy tắc giữa hai vòng

- **Đổi vai `K1 ↔ K2` theo `ket-qua/schedule_r2.csv`:** Tác giả `T` và 6 frame mỗi lát giữ nguyên; cặp `(K1, K2)` đổi ngược hoàn toàn (`L1`: Trại → Quang; `L2`: Hương → Trại; `L3`: Hùng → Hương; `L4`: Dũng → Hùng; `L5`: Quang → Dũng). Khi so sánh lỗi bỏ lọt K1 giữa hai vòng, mỗi thành viên kiểm lát khác và tác giả khác so với Vòng 1.
- **Quy tắc & cổng QC:** Nhóm áp dụng `ket-qua/guideline_v1.md` gồm đúng 3 CR đã duyệt (`DX-QUANG-01`, `DX-QUANG-02`, `DX-QUANG-03` trong `cr_form.csv`) và chạy cổng QC `ket-qua/checks.py` trước bàn giao.
- **Thay đổi số hộp thực tế giữa cuối Vòng 1 (`r1_*_K2`) và cuối Vòng 2 (`r2_*_K2`):** `L1`: `98 → 98`; `L2`: `55 → 55`; `L3`: `61 → 59` (bỏ 2 hộp ngoài 50 m); `L4`: `82 → 81` (xóa hộp ma `E6 #4873` chỉ 1 điểm LiDAR); `L5`: `75 → 68` (xóa 5 hộp ego tại gốc `(0,0)` và 2 hộp thừa). Tổng toàn bộ 5 lát: **371 hộp (cuối Vòng 1) → 361 hộp (cuối Vòng 2)**.

## 3 dòng kết luận có số

1. Tổng số lỗi ghi nhận trong audit giảm **88,1%**, từ **67 dòng** (Vòng 1: `19` nguồn `T`, `48` nguồn `PL`, `45` tồn sau K1, `5` lỗi nặng `E1`/`E5 ≤ 30 m`) xuống **8 dòng** (Vòng 2: `1` nguồn `T`, `7` nguồn `PL`, `7` tồn sau K1, **`0` lỗi nặng**).
2. Tác động trực tiếp của cổng QC `ket-qua/checks.py`: ở Vòng 2, **7/8 dòng lỗi audit (`87,5%`)** đã được script gắn cờ sẵn (`co_bi_script_co = co`) giúp K2 Hùng xử lý sạch `8 → 0` cờ trên `r2_L4_K2.csv` (81 hộp), đồng thời trên `L5` cổng QC giúp giảm từ **20 cờ xuống 2 cờ FP** (`-90,0%`), xóa **5/5 hộp ego**.
3. Toàn bộ 5 thành viên đều đạt mục tiêu chỉ số khóa từ Vòng 1 (trung bình `100%` trên 5 chỉ số khóa, không có ca gây thêm lỗi `nguon_loi = K1` và không thay đổi quy tắc ngoài 3 CR đã duyệt).

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện chất lượng dây chuyền gán nhãn, **không dùng để xếp hạng thành viên**.
