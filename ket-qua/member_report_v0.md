# Báo cáo điểm yếu v0 · 999DoaHong

Audit vòng 1 mô phỏng bằng LiDAR có **7 dòng**, gồm 2 lượt chỉnh đáy và 5 ca còn chờ kiểm Side. Số liệu phản ánh phần việc theo lịch. Mỗi dòng đều có nguồn PL vì đáy của hộp ghép với r0 lệch ≤0,05 m so với bản tác giả.

| Phần / tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| L1 / T1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| L2 / T2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| L3 / T3 | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| L4 / T4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Các số 0 ngoài E2 nghĩa là không có dòng trong audit hiện tại. Xem thêm ứng viên cần kiểm camera ở [QC5](qc5-frames.csv) và cờ script ở [báo cáo script](script_report.md).

| K1 theo lịch vòng 1 | Phần | E2 còn tồn tại ở đầu K2 | Sửa tại K2 | Gây thêm E2 theo phép đo |
| --- | --- | ---: | ---: | ---: |
| T2 | L1 | 0 | 0 | 0 |
| T3 | L2 | 1 | 0 | 0 |
| T4 | L3 | 5 | 1 | 0 |
| T1 | L4 | 0 | 0 | 0 |

## Chỉ số và mục tiêu vòng 2

Chốt trong quy trình mô phỏng trước khi tính vòng 2. Đếm E2 đo được trên cùng tập hộp có ước lượng nền đạt tiêu chí ở bản K2, với ngưỡng 0,30 m. Mục tiêu giảm ít nhất 30% và làm tròn số ca xuống. Với cơ sở bằng 0, ghi thêm công việc kiểm camera và không tính điểm cải thiện từ chỉ số sàn.

| Thành viên | Điểm cần rà ở vòng 1 | Hành động và mục tiêu |
| --- | --- | --- |
| T1 | 0/21 E2 đo được, 6 cờ E6 ở L1 | Giữ 0/21 E2. Đối chiếu camera cho cả 6 cờ E6. |
| T2 | 1/24 E2 ở L2 | Đo Side cho Cyclist s02f10 #6070. Mục tiêu 0/24 E2. |
| T3 | 4/26 E2 ở L3 sau K2 | Căn z khi giữ đủ điểm thân. Mục tiêu ≤2/26 E2. |
| T4 | 0/19 E2 đo được, 196 lượt xóa ở L4 theo ghép BEV | Giữ 0/19 E2. Ưu tiên xác minh cụm còn điểm ở 6 frame L4. |

E2 xuất hiện trong 7/7 dòng audit. ĐX-01 nêu tiêu chí đo nền và độ giữ điểm thân để xử lý các ca có đủ bằng chứng. Xem [phiếu đề xuất](cr_form.csv).
