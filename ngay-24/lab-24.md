# Hồ sơ làm bài · Day 24

Mở `docs/lab-day24.html` bằng trình duyệt từ thư mục đã clone. Chạy các lệnh dưới đây ở thư mục gốc repo. Thay mã nhóm, tài khoản, task ID và đường dẫn bằng giá trị thật. Đặt đường dẫn có dấu cách trong dấu nháy kép.

Để nhập bí danh và frame rồi tạo lịch hai vòng trực quan, mở [trang chia phần việc](../docs/lab/phan-chia-cong-viec.html). Trang tạo `schedule.csv`, `schedule_r2.csv`, `frames.txt` và SHA256; vẫn cần đối chiếu đầu vào với Coach.

Nếu đã giải nén Data-VF vào repo, có thể tạo 24 frame cho nhóm bốn người bằng script. Script chọn mỗi phần việc một đoạn sáu frame liền nhau trong sequence riêng, dùng seed cố định để tái tạo kết quả, rồi ghi `local/frames.txt`, `local/frame_manifest.csv`, hai lịch và `ket-qua/session.md`.

```sh
python scripts/data_vf_schedule.py Data-VF --members T1 T2 T3 T4 --seed 24
```

Thay `T1 T2 T3 T4` bằng bí danh thật. Script chỉ đọc Data-VF đã giải nén, không tải hoặc sao chép dữ liệu; mỗi máy cần có dữ liệu cục bộ để chạy các bước CVAT/pre-label. Chỉ số frame là zero-based: `s01f00` ánh xạ tới BIN đầu tiên theo tên trong `sequence_01/lidar/`. Nếu các tệp đầu ra đã tồn tại, thêm `--force` chỉ khi muốn ghi đè. Đối chiếu manifest với dữ liệu và xác nhận frame/task với Coach trước khi gán nhãn.

## T1–T3 · Chia lượt và xuất snapshot

Coach cấp danh sách mã frame. Lưu vào `local/frames.txt`, theo thứ tự Coach giao, sáu frame mỗi phần việc. Ghi SHA256 in trên terminal vào `ket-qua/session.md`. Lệnh dưới dùng nhóm ba người. Thêm bí danh nếu nhóm có bốn hoặc năm người.

```sh
python scripts/session.py local/frames.txt TA TB TC --out ket-qua/schedule.csv
```

### Tạo task CVAT 3D

Lấy sáu mã ở cột `frames` của L1 trong `schedule.csv`. Ghi mỗi mã một dòng vào `frames_L1.txt` trong [repo Day 14](https://github.com/VinUni-AI20k/K5-L23-Day14-PointPillars-Prelabel). Dùng cùng danh sách để tạo task và chạy PointPillars.

Cài CVAT SDK cùng nhánh với server theo [README](../README.md#chuẩn-bị-nếu-làm-thực-hành-cvat). Nếu repo Day 14 dùng môi trường Python riêng, cài SDK cùng phiên bản vào môi trường đó trước khi chạy `vf_cvat.py`. Ví dụ với CVAT 2.83.0, chạy `python -m pip install "cvat-sdk==2.83.0"` trong môi trường Day 14.

Chạy [bước kiểm setup](../README.md#chuẩn-bị-nếu-làm-thực-hành-cvat) để xác nhận SDK khớp phiên bản và API task hoạt động trước khi dùng CVAT.

Nếu trên máy tác giả đã có task Day 24 do Coach chuẩn bị, mở task đó và kiểm mã của cả sáu frame. Nếu cần tạo task từ ZIP Data-VF chứa BIN, giải nén gói, bật CVAT local rồi chạy lệnh sau từ gốc repo Day 14. Đổi `DAY24-NHOM03-L1` theo mã nhóm và phần việc.

```sh
python scripts/vf_cvat.py prelabel --student DAY24-NHOM03-L1 --task A --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --host http://localhost:8080 --user TEN_DANG_NHAP
```

`--frames` lấy đúng sáu frame được giao. `--task A` đặt hậu tố tên task của công cụ Day 14. Lệnh chuyển BIN sang PCD, ghép ảnh camera có sẵn trong VF và tạo task rỗng với năm nhãn cuboid. Lấy ID từ URL task in trên terminal, mở job và kiểm đủ sáu frame, có ảnh camera dùng để kiểm hướng xe. Nếu lệnh báo task cũ lệch frame, kiểm lại mã nhóm và phần việc rồi báo Coach trước khi tạo lại.

Dùng cuboid **Shape**. K1 và K2 kiểm ngay trên máy tác giả.

### Nạp pre-label và xuất snapshot

Từ repo Day 14, dùng chính file `frames_L1.txt` để chạy PointPillars:

```sh
python scripts/pp_prelabel.py --data "DUONG_DAN_DATA_VF" --frames frames_L1.txt --out local/pp_L1.json
```

Thêm `--config best_config.json` nếu nhóm đã chọn cấu hình chung. Chép JSON vào `local/pp_L1.json` của repo Day 24 rồi chạy:

```sh
python scripts/prelabel.py to-csv local/pp_L1.json --out local/pre_L1.csv
python scripts/prelabel.py push local/pre_L1.csv --host http://localhost:8080 --user TEN_DANG_NHAP --task 123
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task 123 --out ket-qua/snapshots/r0_L1.csv
```

Task phải trống khi nạp pre-label. Nếu Coach đã nạp sẵn đúng pre-label của phần việc, chạy thẳng lệnh `export_snapshot.py` để lấy r0. Nếu lệnh nạp báo có hộp bị bỏ qua, kiểm lại tên frame và nhãn trong task. Sau khi nạp, dùng cùng lệnh xuất ở trên cho từng lượt và đổi đuôi thành `r1_L1_T.csv`, `r1_L1_K1.csv`, `r1_L1_K2.csv`. Xuất ngay sau khi lưu, trước khi chuyền máy. Lặp cho mọi phần việc. Giữ ID của snapshot để nối đúng dòng [audit vòng 1](../templates/audit_log_r1.csv).

```sh
python -m labkit --checkpoint round-1
python scripts/prelabel.py cost ket-qua/snapshots/r0_L1.csv ket-qua/snapshots/r1_L1_K2.csv
```

Chi phí sửa là 0,3 × xóa + 1 × thêm + 0,5 × sửa. Một cặp được tính là sửa khi lớp đổi, IoU dưới 0,70, yaw lệch trên 30°, đáy lệch trên 0,20 m hoặc một chiều lệch trên 15% so với hộp cuối.

## T4–T6 · Sprint và cổng QC

Chép [starter](../scripts/checks_starter.py) thành `ket-qua/checks.py` và thêm ít nhất ba hàm `rule_*`. Ba luật mẫu kiểm đáy, kích thước và số điểm trong hộp. Các tham số `--out` ghi tệp UTF-8 trực tiếp và dùng được trên Windows PowerShell.

```sh
python ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --out ket-qua/flags.csv
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "DUONG_DAN_DATA_VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out ket-qua/script_eval_r1.json
python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_T.csv --data-vf "DUONG_DAN_DATA_VF" --checks ket-qua/checks.py --out ket-qua/bev/r1_L1_T
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out ket-qua/audit_report_r1.json
python scripts/session.py local/frames.txt TA TB TC --round 2 --out ket-qua/schedule_r2.csv
```

`script_eval.py` chạy cả snapshot `_T` và `_K1` của mọi phần việc trong lịch, kể cả khi nhật ký không có dòng lỗi. Lượt 2 nối với `_T`, lượt 3 nối với `_K1`. Đọc JSON để biết số cờ, số cờ khớp và số dòng audit không có hộp hoặc ID tương ứng. Bảng tổng và bảng theo mã lỗi đếm mỗi lỗi một lần. Bảng theo luật và CSV cờ giữ kết quả của từng luật có gắn cờ. Với recall, `null` nghĩa là không có dòng audit đối chiếu được. Với precision, `null` nghĩa là không có cờ để tính. Giữ `null` trong báo cáo, ghi rõ tử số, mẫu số và lý do. Nếu thiếu ca thật để minh họa luật, dùng ca tự tạo và ghi riêng ngoài số đo. Với cờ `khop_audit=0`, mở đúng snapshot ghi trong cột `snapshot` bằng `bev_viz.py` trước khi xác định cờ nhầm.

Vòng 2 giữ tác giả và frame, đổi chỗ K1/K2. Chỉ áp dụng [đề xuất](../templates/cr_form.csv) đã duyệt. Trước khi chuyền, chạy `checks.py` trên bản vừa lưu và ghi số cờ, cờ đã xử lý và lý do giữ lại. Lưu các snapshot `r2_L<n>_T.csv`, `r2_L<n>_K1.csv`, `r2_L<n>_K2.csv`. Dùng [mẫu audit vòng 2](../templates/audit_log_r2.csv). Đo lại bằng `script_eval.py` với `--round 2` và `--schedule ket-qua/schedule_r2.csv`. Trước vòng 2, chốt chỉ số và mục tiêu của từng người. Khi đo lại, giữ cùng định nghĩa, đơn vị và cơ sở so sánh (ví dụ số lỗi trên 10 hộp). Tính mức đạt theo [rubric](../RUBRIC.md#cách-tính-7-điểm-cải-thiện). Ghi rõ vai nào đã đổi và các khác biệt về số hộp, phần việc hoặc quy tắc để giải thích số đo.

## T7–T9 · Nghiệm thu và bàn giao

Khóa các snapshot `r2_L<n>_K2.csv`, lịch và guideline v1. Lấy mẫu có hạn ngạch từ đúng bộ CSV đó và ghi các frame đã quét riêng. Điền [mẫu cuboid](../docs/qc5.csv) và [mẫu quét frame](../docs/qc5-frames.csv). Mở `docs/qc5.html` bằng trình duyệt, nhập tổng, rồi lưu memo `decision.md` hoặc `qc5.pdf`.

```sh
python -m labkit --checkpoint qc
```

Coach so Gold trên cùng bộ CSV v1. Ghi số Coach công bố vào `gold_report.md` và hoàn tất `present.pdf` đủ 5 slide. Khi hồ sơ cuối buổi đã đủ, chạy:

```sh
python -m labkit --checkpoint submit
```

Soát các tệp sẽ commit và nộp URL fork Public theo [hướng dẫn nộp](../SUBMISSION.md).
