# Lịch cá nhân · Day 24

Lịch dưới đây được tạo từ Data-VF cục bộ với seed `24`. Có 4 phần việc, mỗi phần gồm 6 frame liền nhau từ một sequence riêng. Chỉ số frame bắt đầu từ 0. Mã vai đã được đối chiếu với thành viên: T1 là Phong, T2 là Núi, T3 là Trường, T4 là Long.

## Phần việc và frame đã bốc

| Phần việc | Sequence | 6 frame | Tác giả |
| --- | --- | --- | --- |
| L1 | sequence_04 | s04f12–s04f17 | T1 |
| L2 | sequence_02 | s02f10–s02f15 | T2 |
| L3 | sequence_01 | s01f42–s01f47 | T3 |
| L4 | sequence_03 | s03f43–s03f48 | T4 |

Đối chiếu file BIN cụ thể tại `local/frame_manifest.csv`. Danh sách 24 frame và SHA256 nằm trong `local/frames.txt` và `ket-qua/session.md`.

## T1 — Phong

| Vòng | Phần việc | Vai | Việc cần làm |
| --- | --- | --- | --- |
| 1 | L1 | Tác giả | Tạo/mở task L1 trên CVAT của T1, kiểm pre-label, sửa nhãn, lưu snapshot `r1_L1_T.csv`. |
| 1 | L3 | K2 | Sang máy T3, kiểm L3 sau K1, ghi ca còn sót hoặc cần phân xử, xuất `r1_L3_K2.csv`. |
| 1 | L4 | K1 | Sang máy T4, kiểm L4 sau T, ghi audit và sửa ca đã thống nhất, xuất `r1_L4_K1.csv`. |
| 2 | L1 | Tác giả | Giữ task/frame L1, áp dụng guideline v1 và cổng QC, xuất `r2_L1_T.csv`. |
| 2 | L3 | K1 | Sang máy T3, kiểm L3 theo lịch mới, xử lý/ghi cờ script, xuất `r2_L3_K1.csv`. |
| 2 | L4 | K2 | Sang máy T4, kiểm L4 sau K1, xác nhận trạng thái cuối và xuất `r2_L4_K2.csv`. |

## T2 — Núi

| Vòng | Phần việc | Vai | Việc cần làm |
| --- | --- | --- | --- |
| 1 | L1 | K1 | Sang máy T1, kiểm L1 sau T, ghi lỗi/bằng chứng và xuất `r1_L1_K1.csv`. |
| 1 | L2 | Tác giả | Tạo/mở task L2 trên CVAT của T2, kiểm pre-label, sửa nhãn và xuất `r1_L2_T.csv`. |
| 1 | L4 | K2 | Sang máy T4, kiểm L4 sau K1, ghi ca còn sót hoặc cần phân xử, xuất `r1_L4_K2.csv`. |
| 2 | L1 | K2 | Sang máy T1, kiểm L1 sau K1, xác nhận trạng thái cuối và xuất `r2_L1_K2.csv`. |
| 2 | L2 | Tác giả | Giữ task/frame L2, áp dụng guideline v1 và cổng QC, xuất `r2_L2_T.csv`. |
| 2 | L4 | K1 | Sang máy T4, kiểm L4 theo lịch mới, xử lý/ghi cờ script, xuất `r2_L4_K1.csv`. |

## T3 — Trường

| Vòng | Phần việc | Vai | Việc cần làm |
| --- | --- | --- | --- |
| 1 | L1 | K2 | Sang máy T1, kiểm L1 sau K1, ghi ca còn sót hoặc cần phân xử, xuất `r1_L1_K2.csv`. |
| 1 | L2 | K1 | Sang máy T2, kiểm L2 sau T, ghi lỗi/bằng chứng và xuất `r1_L2_K1.csv`. |
| 1 | L3 | Tác giả | Tạo/mở task L3 trên CVAT của T3, kiểm pre-label, sửa nhãn và xuất `r1_L3_T.csv`. |
| 2 | L1 | K1 | Sang máy T1, kiểm L1 theo lịch mới, xử lý/ghi cờ script, xuất `r2_L1_K1.csv`. |
| 2 | L2 | K2 | Sang máy T2, kiểm L2 sau K1, xác nhận trạng thái cuối và xuất `r2_L2_K2.csv`. |
| 2 | L3 | Tác giả | Giữ task/frame L3, áp dụng guideline v1 và cổng QC, xuất `r2_L3_T.csv`. |

## T4 — Long

| Vòng | Phần việc | Vai | Việc cần làm |
| --- | --- | --- | --- |
| 1 | L2 | K2 | Sang máy T2, kiểm L2 sau K1, ghi ca còn sót hoặc cần phân xử, xuất `r1_L2_K2.csv`. |
| 1 | L3 | K1 | Sang máy T3, kiểm L3 sau T, ghi lỗi/bằng chứng và xuất `r1_L3_K1.csv`. |
| 1 | L4 | Tác giả | Tạo/mở task L4 trên CVAT của T4, kiểm pre-label, sửa nhãn và xuất `r1_L4_T.csv`. |
| 2 | L2 | K1 | Sang máy T2, kiểm L2 theo lịch mới, xử lý/ghi cờ script, xuất `r2_L2_K1.csv`. |
| 2 | L3 | K2 | Sang máy T3, kiểm L3 sau K1, xác nhận trạng thái cuối và xuất `r2_L3_K2.csv`. |
| 2 | L4 | Tác giả | Giữ task/frame L4, áp dụng guideline v1 và cổng QC, xuất `r2_L4_T.csv`. |

## Việc chung của cả bốn người

1. Mỗi người giải nén Data-VF và chuẩn bị CVAT local trên máy mình; dữ liệu thô không đưa lên fork.
2. Tác giả giữ task trên máy mình. K1 và K2 lần lượt kiểm trên máy tác giả, không chuyển task sang máy khác.
3. Ghi lỗi ngay vào `audit_log_r1.csv` hoặc `audit_log_r2.csv`; xuất snapshot ngay sau mỗi lượt trước khi bàn giao.
4. Trong sprint, mỗi người chốt chỉ số cải thiện vòng 1 và mục tiêu vòng 2; cả nhóm duyệt thay đổi guideline trước khi áp dụng.
5. Cả nhóm làm QC5 trên bộ `r2_L<n>_K2.csv` đã khóa, hoàn tất báo cáo và trình bày. Mỗi người tự nộp exit ticket.

## Lịch CSV chính thức

- Vòng 1: `schedule.csv`
- Vòng 2: `schedule_r2.csv`
- Seed và SHA256: `session.md`
