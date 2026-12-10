# Thông tin phiên thực hành · Day 24 (Nhóm T12)

- **Mã nhóm:** T12
- **Lớp:** K5-L2
- **Họ tên và MSSV:** xem bảng thành viên trong [TEAM.md](TEAM.md).
- **Đầu mối điều phối & phiên:** `rifujin123`
- **SEED danh sách frame:** `2412` (rút ngẫu nhiên 30 frame duy nhất từ 300 frame `Data-VF/sequence_01..05/lidar/*.bin`, lưu tại `local/frames.txt`)
- **SHA256 danh sách frame (`local/frames.txt`):** `752309af54462b2c366da16c1eda1fd8d130f048919aa95b4a0afefe15ab9177`
- **Thứ tự bí danh chạy `scripts/session.py`:** `quangts2531 rifujin123 Derr viewer1102 PDManh23`

## 1. Lịch chuyền vòng 1 (`ket-qua/schedule.csv`)

| Phần việc | 6 frame được giao | Tác giả (T) | Kiểm 1 (K1) | Kiểm 2 (K2) |
| --- | --- | --- | --- | --- |
| L1 | `s03f54 s05f01 s01f08 s02f55 s04f16 s04f58` | `quangts2531` | `rifujin123` | `Derr` |
| L2 | `s03f44 s02f35 s01f12 s04f43 s05f37 s05f41` | `rifujin123` | `Derr` | `viewer1102` |
| L3 | `s02f00 s04f50 s03f27 s02f52 s01f15 s01f51` | `Derr` | `viewer1102` | `PDManh23` |
| L4 | `s05f29 s04f36 s03f08 s02f25 s02f37 s05f07` | `viewer1102` | `PDManh23` | `quangts2531` |
| L5 | `s02f36 s01f28 s03f14 s01f25 s04f06 s05f22` | `PDManh23` | `quangts2531` | `rifujin123` |

## 2. Lịch chuyền vòng 2 (`ket-qua/schedule_r2.csv` — giữ T & frame, đảo K1/K2)

| Phần việc | 6 frame được giao | Tác giả (T) | Kiểm 1 (K1) | Kiểm 2 (K2) |
| --- | --- | --- | --- | --- |
| L1 | `s03f54 s05f01 s01f08 s02f55 s04f16 s04f58` | `quangts2531` | `Derr` | `rifujin123` |
| L2 | `s03f44 s02f35 s01f12 s04f43 s05f37 s05f41` | `rifujin123` | `viewer1102` | `Derr` |
| L3 | `s02f00 s04f50 s03f27 s02f52 s01f15 s01f51` | `Derr` | `PDManh23` | `viewer1102` |
| L4 | `s05f29 s04f36 s03f08 s02f25 s02f37 s05f07` | `viewer1102` | `quangts2531` | `PDManh23` |
| L5 | `s02f36 s01f28 s03f14 s01f25 s04f06 s05f22` | `PDManh23` | `rifujin123` | `quangts2531` |

## 3. Vai phụ trách cố định trong nhóm

| Vai phụ trách | Thành viên | Sản phẩm chính |
| --- | --- | --- |
| Script & đánh giá luật | `quangts2531` | `ket-qua/checks.py`, `ket-qua/script_report.md` |
| Điều phối fork & hồ sơ nhóm; mỗi thành viên tự nộp URL LMS | `rifujin123` | `TEAM.md`, `ket-qua/session.md`, `schedule.csv`, `schedule_r2.csv` |
| Guideline & mã lỗi | `Derr` | `ket-qua/guideline_v0.md`, `ket-qua/cr_form.csv`, `ket-qua/guideline_v1.md` |
| Audit, snapshot & báo cáo thành viên | `viewer1102` | `ket-qua/audit_log_r1.csv`, `audit_log_r2.csv`, `member_report_v0.md`, `member_report_v1.md` |
| QC 5, Gold & trình bày | `PDManh23` | `ket-qua/qc5.csv`, `qc5-frames.csv`, `decision.md`, `gold_report.md`, `present.pdf` |

## 4. Nhật ký thay đổi phiên & Task ID CVAT local

- Vòng 1 → Vòng 2: giữ nguyên 30 frame và tác giả `T` từng phần, đảo chéo vai `K1` ↔ `K2` theo `schedule_r2.csv`.
- Task ID CVAT 3D local từng phần (`http://localhost:8080`, CVAT `2.83.0` + `cvat-sdk 2.83.0`, pre-label PointPillars dùng `best_config.json`):
  - `L1 (quangts2531)`: Task `#41` (`D14-DAY24-T12-L1-A`, 83 hộp r0)
  - `L2 (rifujin123)`: Task `#42` (`D14-DAY24-T12-L2-A`, 69 hộp r0)
  - `L3 (Derr)`: Task `#43` (`D14-DAY24-T12-L3-A`, 56 hộp r0)
  - `L4 (viewer1102)`: Task `#44` (`D14-DAY24-T12-L4-A`, 94 hộp r0)
  - `L5 (PDManh23)`: Task `#45` (`D14-DAY24-T12-L5-A`, 93 hộp r0)
