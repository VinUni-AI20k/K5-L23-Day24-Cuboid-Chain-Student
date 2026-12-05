# Hồ sơ làm bài · Day 24

Đọc [lab chi tiết](../docs/lab-day24.html) để biết thao tác từng lượt. Dùng trang này như sổ tay lệnh và ghi kết quả trong thư mục riêng của nhóm.

## T1–T3 · Chia lượt và xuất snapshot

Coach cấp `frames.txt` với sáu frame cho mỗi phần việc. Thay bí danh, task ID và địa chỉ CVAT theo phân công.

```sh
mkdir -p ket-qua/snapshots
python scripts/session.py local/frames.txt TA TB TC TD > ket-qua/schedule.csv
python scripts/export_snapshot.py --host http://localhost:8080 --user TEN_DANG_NHAP --task ID_TASK --out ket-qua/snapshots/r1_L1_K2.csv
```

Ghi SHA256 danh sách frame hiện trên terminal vào `session.md`. Chạy lệnh xuất với tên riêng cho r0 rồi cho T, K1 và K2. Giữ ID ở mỗi snapshot để nối audit đúng phiên bản. Chép [mẫu audit vòng 1](../templates/audit_log_r1.csv) vào hồ sơ riêng.

## T4–T6 · Sprint và cổng QC

Chép [starter](../scripts/checks_starter.py) thành `ket-qua/checks.py`. Thêm ít nhất ba hàm `rule_*`. Ba luật mẫu kiểm đáy, kích thước và số điểm trong hộp. Mở lại hình để xác nhận mỗi cờ.

```sh
python ket-qua/checks.py ket-qua/snapshots/r1_L1_T.csv --data-vf /duong-dan/Data-VF > ket-qua/flags.csv
python scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --data-vf /duong-dan/Data-VF --round 1 --flags-out ket-qua/flags_eval_r1.csv > ket-qua/script_eval_r1.json
python scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_T.csv --data-vf /duong-dan/Data-VF --checks ket-qua/checks.py --out ket-qua/bev/
python scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv > ket-qua/audit_report.json
python scripts/session.py local/frames.txt TA TB TC TD --round 2 > ket-qua/schedule_r2.csv
```

Đo recall/precision bằng `script_eval.py`, không chạy luật trên `r1_*_K2.csv`: lỗi trong nhật ký đã được sửa ở K2 nên recall gần 0. Dòng lượt 2 được chấm trên snapshot `_T`, dòng lượt 3 trên `_K1`; precision là cận dưới, mở cờ `khop_audit=0` bằng `bev_viz.py` (cần `pip install matplotlib`) trước khi kết luận cờ nhầm. Vòng 2 dùng `session.py --round 2` để đổi K1/K2. Pre-label PointPillars (`vf_cvat.py prelabel`, `pp_compare.py`) nằm ở repo Day 14 `VinUni-AI20k/K5-L23-Day14-PointPillars-Prelabel`. `scripts/prelabel.py` đọc JSON của `pp_prelabel.py`: `to-csv` ra snapshot, `push` đẩy vào task CVAT 3D trống, `cost` đo công sửa (0,3·xoá + 1·thêm + 0,5·sửa).

Với `--audit` của checks.py (chỉ để thử nhanh trên một snapshot chưa sửa), cung cấp nhật ký đã đối chiếu ID với chính snapshot đang kiểm. Báo số dòng chưa nối được, chẳng hạn vật thiếu hộp. `null` biểu thị mẫu số bằng 0. Dùng [form đề xuất](../templates/cr_form.csv) và [mẫu audit v2](../templates/audit_log_r2.csv) cho vòng 2.

## T7–T9 · Nghiệm thu và bàn giao

Khóa v1. Điền [mẫu cuboid](../docs/qc5.csv) và [mẫu quét frame](../docs/qc5-frames.csv). Tính quyết định với [Phiếu QC 5](../docs/qc5.html) rồi lưu memo `decision.md` hoặc `qc5.pdf`. Chỉ ghi số coach công bố vào `gold_report.md`. Dùng [checklist nộp](../SUBMISSION.md) để soát hồ sơ.
