# Ghi chú bàn giao vòng 1

## L2 · Trại kiểm K1 cho Quang

- Tác giả: Quang (`Quang` trong lịch).
- Người kiểm: Trại (`Trai` trong lịch).
- Vòng: 1; vai K1; lượt kiểm: 2.
- Ngày ghi nhận: 2026-12-10.
- Snapshot bàn giao gốc 46 hộp lưu tại `snapshots/doi-chieu/r1_L2_K1_task52.csv`; file `snapshots/r1_L2_K1.csv` trên main hiện đã được sửa về đúng bản này. Lần đo hiện hành dùng trực tiếp 10 bản T/K1 trong snapshots gốc.
- Bản GitHub do Trại chỉ định: nhánh `quang`, mốc `9b5ec42d2a7736c20ac7120dcf8f112d65390606`; đã đối chiếu file 46 hộp trùng từng byte với file Trại gửi. SHA256: `2279e4ee8743a7eab6c9f97d5d78aef0016e9348a90a6c990ef24d91b310cf76`. Bản 55 hộp trên main là bản khác, chưa dùng làm bằng chứng lượt này.

Theo xác nhận của Trại, đã kiểm đủ 6 frame L2 và chưa phát hiện lỗi; giữ nguyên nhãn. Đây là kết quả lượt kiểm, không phải khẳng định không còn lỗi trong dữ liệu.

| Frame | Số cuboid |
| --- | ---: |
| s02f05 | 12 |
| s02f15 | 9 |
| s02f25 | 6 |
| s02f35 | 9 |
| s02f45 | 4 |
| s02f55 | 6 |
| **Tổng** | **46** |

Không thêm dòng lỗi cho lượt kiểm này vào audit cá nhân `audit_r1_Trai.csv`, vì nhật ký ghi mỗi lỗi tìm được thành một dòng. Ghi chú này lưu bằng chứng bàn giao cho lượt không phát hiện lỗi.

Lượt tiếp theo: Hương kiểm K2 trên máy tác giả Quang, lưu và xuất `r1_L2_K2.csv`; ghi các lỗi tìm được vào audit với lượt 3.

## L1 · Trại kiểm K2 cho Dũng

- Tác giả: Dũng (`Dung`); K1: Quang; K2: Trại (`Trai`).
- Vòng: 1; lượt kiểm của Trại: 3.
- Snapshot bàn giao: `snapshots/r1_L1_K2.csv`, 98 cuboid, đủ 6 frame L1.
- Audit cá nhân bàn giao Hùng: `audit_r1_Trai.csv`, chỉ 8 dòng K2 do Trại kiểm Dũng. Bảng 34 dòng từng dùng đo thử được lưu riêng ở `measurement_inputs/r1/audit_log_r1_trial.csv`.

### Các ca E8 trong hồ sơ K2 của Trại

| Frame | Box ID trong CSV | Mã lỗi | Mức | Trạng thái |
| --- | --- | --- | --- | --- |
| s01f45 | 4731 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |
| s01f45 | 4737 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |
| s01f45 | 4744 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |
| s01f45 | 4761 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |
| s01f55 | 4776 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |
| s01f55 | 4779 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |
| s01f55 | 4780 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |
| s01f55 | 4791 | E8 | nhẹ | Audit ghi đã sửa; snapshot K2 có occluded=1 |

### Cập nhật theo audit chính thức của Hùng

- Audit ban đầu có 58 dòng qua PR #14; bản hiện hành đã được Hùng bổ sung 9 E5 L2 thành 67 dòng, commit f44e1a2 qua PR #20. Đã đối chiếu đủ 8 dòng Trại kiểm Dũng, không đổi nội dung.
- Bốn dòng Quang kiểm Dũng từng để trống nguồn (s01f35 #4713 E3/E2, #4716 E7; s01f45 #4761 E7) nay được audit chính thức ghi T. Lấy theo bản nhóm, không còn chờ điền nguồn các trường này.
- Cả 8 ca E8 Trại ghi khớp K1 occluded=0 sang K2=1; script bắt 7/8 trên K1.
- Nhận xét ban đầu về phần xe/gương vẫn chưa đủ đối chiếu để thêm E3; không tự tạo dòng lỗi ngoài audit đã xác nhận.

Phần L2 của Quang vẫn giữ kết quả: Trại kiểm K1, chưa phát hiện lỗi; không thêm dòng lỗi L2 vào audit.

## Kết quả đo trên audit chính thức

- Bảng 34 dòng ở `measurement_inputs/r1/audit_log_r1_trial.csv` chỉ lưu lịch sử, không dùng trong lần đo hiện hành.
- Đã chạy audit 67 dòng trên 10 snapshot T/K1, 729 lượt hộp trong 50 m. L2 K1 gốc hiện đã là bản 46 hộp đúng lượt kiểm.
- Đối chiếu được 56 lỗi có hộp, khớp 23/161 cờ: recall 41,07%, precision tối thiểu 14,29%. Một E3 ngoài 50 m và 10 E5 chưa có cuboid đầu vào được ghi riêng. Nếu tính cả E5 trong phạm vi: 23/66 = 34,85%.
- Nguồn/hash xem `audit_sources_r1.json` và `qc_input_manifest.json`; kết quả hiện hành xem `script_report.md`, `script_eval_r1.json`, `flags_eval_r1.csv`, `audit_report_r1.json`.
- Kết quả này hoàn tất bước lấy audit nhóm và đo lại vòng 1, chưa xác nhận các lượt gán/kiểm vòng 2 đã thực hiện.

## Sửa file L2 K1 sau merge

Đã đồng bộ lại `snapshots/r1_L2_K1.csv` về đúng 46 hộp từ bản sửa a5421f7 của Quang, khớp file Trại gửi và đầu vào đã dùng đo QC. Bản ghép 101 hộp ở main a7740c4 là lịch sử, không còn là bản main hiện hành. Dấu vết xem `L2_K1_integrity.md`; số đo có hộp giữ nguyên, phần E5 được cập nhật theo audit 67 dòng.
