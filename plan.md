# Kế hoạch nhóm Shrimp · Day 24 Dây chuyền cuboid

- Lớp: L3 · Fork: https://github.com/doantunglam/K5-L3-DAY24-Shrimp-CuboidChain
- Lead: TA (`doantunglam`)
- Mục tiêu: **Release có căn cứ**, F1 gold ≥ 0,85, ≤ 1 ca ngược đầu, script ≥ 6 luật với recall/precision có tử số và mẫu số.

## 1. Phân công

| Mã | GitHub | Phần việc (làm T) | Vai chung của cả buổi |
| --- | --- | --- | --- |
| TA | `doantunglam` | L1 | **Lead**: sinh lịch, gom audit và snapshot, chốt guideline v1, soát hồ sơ, push |
| TB | `plastma65` | L2 | **Script**: `ket-qua/checks.py`, `script_report.md` |
| TC | `duchanhdev` | L3 | **Guideline và mã lỗi**: `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` |
| TD | `thinhnguyen83205` | L4 | **QC5**: `qc5.csv`, `qc5-frames.csv`, `decision.md` |
| TE | `hung096849` | L5 | **Trình bày**: `present.pdf` 5 slide, `gold_report.md` |

Lịch K1/K2 hai vòng ở `TEAM.md`. Quy tắc: máy của tác giả giữ task CVAT. K1 rồi K2 sang máy tác giả để kiểm và xuất snapshot, không chuyển task sang máy khác.

## 2. Mỗi người luôn làm (cả 5 người)

1. Gán nhãn phần T của mình, 6 frame, rồi kiểm làm K1 và K2 cho hai phần của người khác.
2. Ghi audit **ngay khi kiểm**: mỗi lỗi một dòng, có mã E1–E8, mức, bằng chứng.
3. Xuất snapshot ngay sau khi lưu, **trước khi chuyền máy**.
4. Trước vòng 2: chốt **một chỉ số cá nhân và mục tiêu** (ví dụ "số lỗi E2 trên 10 hộp: 5 → 2"). Đo lại ở vòng 2 cùng định nghĩa.
5. Viết `member_report_v0.md` (trước vòng 2) và `member_report_v1.md` (sau vòng 2), mỗi người một mục.
6. Làm exit ticket 3 câu.

## 3. Ai sửa file nào (tránh xung đột git)

| File / thư mục | Chủ | Người khác |
| --- | --- | --- |
| `TEAM.md`, `plan.md`, `ket-qua/session.md`, `schedule*.csv`, `guideline_v1.md` (bản chốt) | TA | gửi đề xuất |
| `ket-qua/checks.py`, `script_report.md`, `flags*.csv`, `script_eval_*.json` | TB | gửi luật mới cho TB |
| `ket-qua/guideline_v0.md`, `cr_form.csv`, bảng mã lỗi | TC | |
| `ket-qua/qc5.csv`, `qc5-frames.csv`, `decision.md` | TD | |
| `ket-qua/present.pdf`, `gold_report.md` | TE | |
| `ket-qua/snapshots/<lượt của mình>.csv`, `audit_log_r1/r2.csv` | mỗi người ghi dòng của mình; TA gộp | |

Mỗi người làm trên nhánh `<mã>/<việc>` (ví dụ `tb/checks`) và mở PR vào `main`, TA gộp. Riêng audit: mỗi người ghi vào `local/audit_<mã>.csv`, rồi gửi TA gộp vào `ket-qua/audit_log_r*.csv`.

## 4. Lịch buổi 240 phút và việc từng người

| Giờ | Chặng | TA (Lead) | TB | TC | TD | TE |
| --- | --- | --- | --- | --- | --- | --- |
| 14:00–14:45 | T1–T2 chia vai, pre-label | Lưu `frames.txt`, ghi SHA256, sinh `schedule.csv`, gửi cả nhóm | Chạy `pp_prelabel` cho L2, nạp pre-label, xuất `r0_L2` | Chốt guideline v0, kiểm mã lỗi E1–E8 | Tạo task + pre-label L4, `r0_L4` | Tạo task + pre-label L5, `r0_L5`; làm L1 của TA nếu TA bận điều phối |
| 14:45–15:30 | T3 vòng 1 | T → K1 → K2 theo lịch; sau mỗi lượt xuất snapshot; gộp audit | như TA | như TA | như TA | như TA |
| 15:30–16:30 | T4–T5 script, guideline v1 | Chạy `script_eval`, duyệt `cr_form`, chốt guideline v1 | Viết ≥ 6 luật, đo recall/precision, `script_report.md` | Tổng hợp điểm yếu từ audit, soạn đề xuất đổi guideline | Chuẩn bị khung lấy mẫu QC5 (hạn ngạch theo L1–L5) | Dựng khung `present.pdf`; mỗi người chốt chỉ số cá nhân |
| 16:30–17:10 | T6 vòng 2 | `session.py --round 2`, gộp audit r2 | Chạy `checks.py` trước mỗi lượt chuyền, ghi số cờ | Kiểm cổng QC: cờ nào đã xử lý, vì sao giữ lại | Soát sơ bộ frame trống để tìm E5 | Ghi số trước/sau cho từng người |
| 17:10–17:35 | T7–T8 QC5, gold | Khóa `r2_L*_K2.csv`, chạy `labkit --checkpoint qc`; ký quyết định | Chạy lại script trên bộ khóa | Đối chiếu mã lỗi khi quét | Rút ≥ 60 cuboid ≤ 50 m, quét frame, `decision.md` | Ghi số coach chiếu vào `gold_report.md` |
| 17:35–18:00 | T9 trình bày | Chạy `labkit --checkpoint submit`, soát `git diff --cached --name-only`, push | Phần script trong slide | Phần guideline trong slide | Phần QC5 trong slide | Hoàn tất `present.pdf` 5 slide, mỗi kết luận có số |

## 5. Quy ước đặt tên và lệnh chung

- Snapshot: `r0_L<n>.csv`, `r1_L<n>_{T,K1,K2}.csv`, `r2_L<n>_{T,K1,K2}.csv`, đặt ở `ket-qua/snapshots/`.
- Trên Windows đặt `$env:PYTHONUTF8=1` trước khi chạy script. Địa chỉ CVAT luôn là `http://localhost:8080` (không dùng `127.0.0.1`, vì máy có Apache chiếm cổng 8080 ở địa chỉ đó). CVAT 2.8x, SDK cùng nhánh.
- Lệnh xuất snapshot: `python scripts/export_snapshot.py --host http://localhost:8080 --user <user> --task <id> --out ket-qua/snapshots/<tên>.csv`.
- Các lệnh đầy đủ: `ngay-24/lab-24.md`. Kiểm hồ sơ: `python -m labkit --checkpoint round-1 | qc | submit`.

## 6. Việc cần chuẩn bị trước buổi (hạn: trước giờ lab)

| Việc | Ai | Xong khi |
| --- | --- | --- |
| Accept lời mời collaborator, clone fork | TB, TC, TD, TE | `git remote -v` thấy fork |
| Cài môi trường: `pip install -r requirements.txt "cvat-sdk==<nhánh CVAT của bạn>"` | tất cả | `python check_setup.py ...` báo **Sẵn sàng** |
| Có Data-VF (ZIP của coach) giải nén ngoài repo | tất cả | đường dẫn trong lệnh `--data-vf` |
| Tạo tài khoản CVAT local và thử mở một task 3D | tất cả | thấy point cloud và ảnh camera |
| Chạy thử `pp_prelabel.py` ở repo Day 14 của mình | tất cả | ra file JSON |
| Đọc hướng dẫn `docs/lab-day24.html` mục E1–E8 và `RUBRIC.md` | tất cả | |

## 7. Quy định cần nhớ (xem `RULES.md`)

- **Không commit** BIN/PCD, ảnh camera, ảnh BEV, hay gold của coach. PDF chỉ có bảng, biểu đồ, sơ đồ, không chèn ảnh chụp CVAT.
- Ca mơ hồ: ghi bằng chứng quan sát được vào audit rồi chuyển phân xử. Chỉ áp dụng thay đổi guideline đã duyệt.
- Phản hồi về người kiểm dùng ngôn ngữ nghề nghiệp ("lỗi E2 ở xe xa, hành động: kiểm z đáy ở view bên trước khi lưu"), không xếp hạng người.
- Nộp: mỗi người nộp URL fork lên LMS trước hạn của coach (mặc định 23:59 giờ Việt Nam trong ngày lab).

## 8. Rủi ro

| Mức | Rủi ro | Cách xử lý |
| --- | --- | --- |
| Cao | Lộ dữ liệu VF hoặc gold lên fork Public | `.gitignore` đã chặn; TA soát `git diff --cached --name-only` trước mỗi push |
| Cao | Mất snapshot vì xuất sau khi chuyền máy | Xuất ngay sau khi lưu |
| Trung bình | Cờ script không nối được audit vì lệch ID hoặc frame | Ghi `box_id` và `frame` đúng snapshot đang đo |
| Trung bình | Chỉ số cá nhân không đo được hai vòng | Chốt định nghĩa và mẫu số trước vòng 2 |
| Thấp | Hết giờ ở phần trình bày | TE dựng khung sớm, điền số ở 17:35 |
