# Phân công và tình trạng hồ sơ · Nhóm T12

Cập nhật theo hồ sơ trong `ket-qua/` do Giang (`Derr`) đẩy lên và lịch hiện có trên nhánh `main`. Dấu **[x]** nghĩa là tài liệu hoặc kết quả đã có trong repo; không tự xác nhận thao tác gán nhãn, kiểm chéo hay số liệu đã được Coach kiểm chứng. Các thành viên cần đối chiếu với công việc thực tế của mình.

## Vai trò và lịch kiểm

| Phần | Tác giả | Vòng 1: K1 → K2 | Vòng 2: K1 → K2 | Đầu mối |
|---|---|---|---|---|
| L1 | quangts2531 | rifujin123 → Derr | Derr → rifujin123 | Sprint script |
| L2 | rifujin123 | Derr → viewer1102 | viewer1102 → Derr | Điều phối và hồ sơ |
| L3 | Derr (Giang) | viewer1102 → PDManh23 | PDManh23 → viewer1102 | Guideline và mã lỗi |
| L4 | viewer1102 | PDManh23 → quangts2531 | quangts2531 → PDManh23 | Audit, snapshot và báo cáo thành viên |
| L5 | PDManh23 | quangts2531 → rifujin123 | rifujin123 → quangts2531 | QC 5 và trình bày |

T là tác giả; K1 và K2 kiểm trên máy tác giả. Vòng 2 giữ tác giả và frame, đảo thứ tự K1/K2. Vai đầu mối theo dõi và tổng hợp; mọi người vẫn chịu trách nhiệm xác nhận phần việc của mình.

## 30 frame theo hồ sơ nhóm

Theo [`ket-qua/session.md`](ket-qua/session.md) và [`ket-qua/schedule.csv`](ket-qua/schedule.csv), seed trong hồ sơ là **2412**, SHA-256 danh sách frame là `752309af54462b2c366da16c1eda1fd8d130f048919aa95b4a0afefe15ab9177`.

| Phần | Tác giả | 6 frame |
|---|---|---|
| L1 | quangts2531 | `s03f54`, `s05f01`, `s01f08`, `s02f55`, `s04f16`, `s04f58` |
| L2 | rifujin123 | `s03f44`, `s02f35`, `s01f12`, `s04f43`, `s05f37`, `s05f41` |
| L3 | Derr | `s02f00`, `s04f50`, `s03f27`, `s02f52`, `s01f15`, `s01f51` |
| L4 | viewer1102 | `s05f29`, `s04f36`, `s03f08`, `s02f25`, `s02f37`, `s05f07` |
| L5 | PDManh23 | `s02f36`, `s01f28`, `s03f14`, `s01f25`, `s04f06`, `s05f22` |

**Cần đối chiếu:** task CVAT local số 57 của rifujin123 đã được tạo trước đó với seed `24122026` và bộ L2 khác. Không dùng task này làm bằng chứng cho L2 trong bảng trên nếu chưa xác nhận và xử lý sự khác biệt. Kiểm tra thêm danh sách Coach giao trước khi nộp.

## Hồ sơ đã có trong repo

- [x] Lịch hai vòng, thông tin phiên và danh sách vai: `schedule.csv`, `schedule_r2.csv`, `session.md`, `TEAM.md`.
- [x] Guideline v0/v1, mã lỗi và phiếu đề xuất thay đổi: `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv`.
- [x] Snapshot `r0`, `T`, `K1`, `K2` cho L1–L5 ở các vòng; audit và báo cáo hai vòng trong `ket-qua/`.
- [x] `checks.py`, báo cáo và số liệu đánh giá script; lần kiểm tra lại vòng 1 khớp recall `68/117` và precision tối thiểu `68/136`.
- [x] Bộ biểu mẫu QC 5, quyết định lô ghi **Release**, báo cáo thành viên hai vòng và `present.pdf` 5 trang.
- [ ] Xác minh với từng người rằng các snapshot, audit, kết quả QC và nhận xét phản ánh đúng công việc đã thực hiện trên đúng frame; làm lại hoặc chỉnh sửa chỗ chưa có bằng chứng.
- [ ] Xác nhận danh sách frame/seed với Coach và thống nhất với task CVAT trước khi dùng hồ sơ để nộp.
- [ ] Ghi đúng commit đã chứa bộ `r2_L<n>_K2.csv` khi khóa v1. `decision.md` ghi `f36c946-v1-locked`, nhưng commit `f36c946` chưa chứa các snapshot v1.
- [ ] Đối chiếu Gold khi Coach mở và điền số thực tế vào `gold_report.md`; mỗi người làm exit ticket 3 câu và tự nộp URL fork lên LMS.

## quangts2531 · L1 và script

- [x] Trong hồ sơ đã có snapshot L1 hai vòng, `checks.py` gồm 8 luật và `script_report.md` cùng kết quả đánh giá.
- [ ] Xác nhận việc gán/sửa L1 và kiểm **L5 K1, L4 K2 ở vòng 1**; **L4 K1, L5 K2 ở vòng 2** đúng với audit và snapshot.
- [ ] Rà lại các cờ chưa khớp audit, kết quả trên cả hai vòng và bằng chứng cổng QC; giải thích `null` và các giới hạn bỏ sót.
- [ ] Đối chiếu điểm yếu, mục tiêu và kết quả cá nhân trong `member_report_v0.md` / `member_report_v1.md`.

## rifujin123 · L2, điều phối và nộp bài

- [x] Fork nhóm đã có hồ sơ, hai lịch và bảng phân vai; repo có snapshot L2 ở hai vòng.
- [ ] So sánh 6 frame L2 trong lịch với task 57, làm rõ với nhóm/Coach bộ nào được dùng; tổ chức tạo hoặc kiểm task phù hợp nếu cần.
- [ ] Xác nhận việc gán/sửa L2 và kiểm **L1 K1, L5 K2 ở vòng 1**; **L5 K1, L1 K2 ở vòng 2** theo audit và snapshot.
- [ ] Phối hợp làm rõ các kết quả chưa có bằng chứng, sửa mốc khóa v1 và đối chiếu chỉ số cá nhân hai vòng.
- [ ] Chạy các checkpoint `round-1`, `qc`, `submit`; kiểm hình thức và nội dung trước khi commit/push hồ sơ cuối.
- [ ] Kiểm fork Public, gửi đường dẫn để từng thành viên tự nộp LMS; hoàn thành exit ticket riêng.

## Derr (Giang) · L3, guideline và mã lỗi

- [x] Repo có `guideline_v0.md`, `guideline_v1.md`, changelog và `cr_form.csv`; commit `1dfbcbd` bổ sung hồ sơ nhóm hai vòng, script, QC và slide.
- [x] Repo có đủ snapshot L3 theo các mốc trong lịch.
- [ ] Xác nhận việc gán/sửa L3 và kiểm **L2 K1, L1 K2 ở vòng 1**; **L1 K1, L2 K2 ở vòng 2** đúng với công việc thực tế.
- [ ] Kiểm guideline v0 đáp ứng giới hạn một trang khi trình bày; xác nhận các đề xuất được duyệt và bằng chứng áp dụng.
- [ ] Làm rõ cách tính 5 dòng `E2` vòng 2 có độ lệch `0,21–0,29 m` so với ngưỡng audit `> 0,30 m` khi so sánh kết quả hai vòng.
- [ ] Phân xử ca mơ hồ cùng nhóm/Coach và cập nhật hồ sơ khi có kết luận.

## viewer1102 · L4, audit và báo cáo thành viên

- [x] Repo có audit hai vòng, snapshot L4 và báo cáo `member_report_v0.md`, `member_report_v1.md` cho cả 5 người.
- [ ] Xác nhận việc gán/sửa L4 và kiểm **L3 K1, L2 K2 ở vòng 1**; **L2 K1, L3 K2 ở vòng 2** theo bằng chứng thực tế.
- [ ] Đối chiếu frame, ID, nguồn snapshot, mã lỗi, mức và bằng chứng audit; bổ sung hoặc sửa các dòng chưa xác minh.
- [ ] Cùng Derr rà cách tính 5 dòng `E2` vòng 2 và tính lại điểm cải thiện nếu cần; xác nhận mục tiêu của từng người đã chốt trước vòng 2.
- [ ] Phối hợp khóa bộ `r2_L<n>_K2.csv`, ghi commit chính xác và dùng cùng bộ cho QC 5 và Gold.

## PDManh23 · L5, QC 5 và trình bày

- [x] Repo có snapshot L5, `qc5.csv` (60 mẫu), `qc5-frames.csv` (5 frame), `decision.md` và `present.pdf` 5 trang.
- [ ] Xác nhận việc gán/sửa L5 và kiểm **L4 K1, L3 K2 ở vòng 1**; **L3 K1, L4 K2 ở vòng 2** theo bằng chứng thực tế.
- [ ] Đối chiếu mẫu QC với bộ v1 thực tế, xác nhận hạn ngạch phần việc, frame bẫy, lớp và khoảng cách; kiểm lại kết quả quét vật thiếu hộp.
- [ ] Sửa mốc commit khóa v1 trong quyết định sau khi nhóm xác nhận; đối chiếu lại căn cứ Release và chuyển ca thiếu bằng chứng để phân xử.
- [ ] Khi Coach mở Gold, ghi số được công bố vào `gold_report.md`; rà 5 slide và cập nhật các kết luận có số liệu đã xác minh.

## Kiểm tra trước khi nộp

```powershell
python -m labkit --checkpoint round-1
python -m labkit --checkpoint qc
python -m labkit --checkpoint submit
```

Các lệnh chỉ kiểm hình thức, không xác minh nội dung. Không commit Data-VF, BIN/PCD, ảnh camera, ảnh BEV, Gold hay thông tin đăng nhập. PDF chỉ dùng bảng, biểu đồ và sơ đồ. Xem [SUBMISSION.md](SUBMISSION.md), [RUBRIC.md](RUBRIC.md) và [ngay-24/lab-24.md](ngay-24/lab-24.md).
