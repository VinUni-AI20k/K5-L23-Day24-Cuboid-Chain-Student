# Báo cáo điểm yếu v0 · Nhóm T12

- **Đầu mối tổng hợp:** `viewer1102`
- **Nguồn:** `audit_log_r1.csv` (120 dòng audit; 120/120 dòng = 100,0% đủ mã lỗi, mức và bằng chứng).
- **Đơn vị thống nhất cho so sánh hai vòng:** số lỗi nguồn tác giả (`nguon_loi = T`) trên 10 cuboid của phần việc (cùng định nghĩa `E1`–`E8` giữa vòng 1 và vòng 2).

## Bảng 1 · Mã lỗi × tác giả (`nguon_loi = T`)

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng lỗi | Số hộp `_T` | Lỗi / 10 hộp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| quangts2531 | 2 | 7 | 1 | 2 | 0 | 0 | 1 | 11 | 24 | 82 | 2.93 |
| rifujin123 | 0 | 8 | 1 | 2 | 1 | 0 | 6 | 3 | 21 | 68 | 3.09 |
| Derr | 0 | 7 | 1 | 0 | 0 | 0 | 3 | 2 | 13 | 57 | 2.28 |
| viewer1102 | 1 | 9 | 0 | 0 | 2 | 0 | 4 | 4 | 20 | 93 | 2.15 |
| PDManh23 | 2 | 12 | 1 | 4 | 0 | 0 | 1 | 7 | 27 | 93 | 2.90 |

## Bảng 2 · Lỗi bị bỏ lọt × người kiểm K1 (K1 bỏ, K2 mới bắt)

| Người kiểm (K1) | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng bỏ lọt | Gây thêm (`nguon_loi=K1`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| quangts2531 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 | 6 | 0 |
| rifujin123 | 0 | 2 | 0 | 0 | 0 | 1 | 1 | 0 | 4 | 1 |
| Derr | 0 | 2 | 1 | 1 | 0 | 1 | 3 | 1 | 9 | 0 |
| viewer1102 | 0 | 3 | 0 | 0 | 0 | 1 | 2 | 0 | 6 | 0 |
| PDManh23 | 0 | 2 | 0 | 0 | 1 | 0 | 2 | 1 | 6 | 0 |

*(Ghi chú ca gây thêm: tại lượt 2 phần L1 `s01f08 #4437`, `rifujin123` nâng đáy hộp lên +0,42 m so với `r1_L1_T.csv`; K2 `Derr` phát hiện ở lượt 3 và hạ lại sát mặt đường.)*

## Mỗi người một điểm yếu, một hành động đo được trước vòng 2

| Thành viên | Điểm yếu vòng 1 (có số liệu) | Chỉ số vòng 1 (lỗi/10 hộp) | Mục tiêu vòng 2 | Hành động đo được ở vòng 2 |
| --- | --- | ---: | ---: | --- |
| `quangts2531` | `E8` chiếm 11/24 lỗi tác giả (kèm `E2` 7/24) | 2.93 | ≤ 1.46 | Rà ảnh camera theo `DX-02` (che khuất ≥ 20% → bật `occluded=1`) và chạy cổng `R_DAY` trước khi xuất `r2_L1_T.csv`. |
| `rifujin123` | `E2` chiếm 8/21 và `E7` chiếm 6/21 lỗi tác giả | 3.09 | ≤ 1.54 | Kiểm đáy mọi hộp ở Side view theo `DX-01` (≤ 0,20 m) và chạy cổng `R_DAY` + `R_CENTER_SHIFT` trước khi chuyền. |
| `Derr` | `E2` chiếm 7/13 lỗi tác giả (53,8%) | 2.28 | ≤ 1.14 | Hạ/nâng nguyên hộp sát hàng điểm mặt đất ở Side view theo `DX-01` và xử lý 100% cờ `R_DAY` / `R_CENTER_SHIFT` ở cổng QC. |
| `viewer1102` | `E2` chiếm 9/20 lỗi tác giả và thiếu 2 `Truck` `E5` | 2.15 | ≤ 1.08 | Chạy cổng `R_DAY` xử lý toàn bộ đáy lệch > 0,20 m và quét cụm điểm xe lớn trên camera để không sót `Truck`/`Bus`. |
| `PDManh23` | `E2` chiếm 12/27 lỗi tác giả (kèm `E4` 4/27 và `E8` 7/27) | 2.90 | ≤ 1.45 | Kiểm Side view theo `DX-01`, đối chiếu đèn hậu & ranh giới `Car/Cyclist/Truck` trên camera theo `DX-04` trước khi lưu. |

## Lỗi lặp lại cả nhóm → Đề xuất đổi quy tắc (`cr_form.csv`)

| Mã lỗi | Tổng số lần (120 dòng) | Quy tắc liên quan | Mã đề xuất (`cr_form.csv`) | Trạng thái |
| --- | ---: | --- | --- | --- |
| `E2` | 44 (36,7%) | `R-T12-04` | `DX-01` | `da_duyet` |
| `E8` | 27 (22,5%) | `R-T12-01` | `DX-02` | `da_duyet` |
| `E7` | 15 (12,5%) | `R-T12-06` | `DX-03` | `da_duyet` |
| `E1` | 10 (8,3%) | `R-T12-03` | `DX-04` | `da_duyet` |
| `E6` | 9 (7,5%) | `R-T12-02` | `DX-05` | `tu_choi` (giữ đối chiếu camera) |

## Lưu ý

Báo cáo này là phản hồi nghề nghiệp nhằm cải thiện quy trình vòng 2, không dùng để xếp hạng thành viên.
