# Ghi chú bàn giao vòng 1

## L2 · Trại kiểm K1 cho Quang

- Tác giả: Quang (`Quang` trong lịch).
- Người kiểm: Trại (`Trai` trong lịch).
- Vòng: 1; vai K1; lượt kiểm: 2.
- Ngày ghi nhận: 2026-12-10.
- Snapshot bàn giao: `snapshots/r1_L2_K1.csv`.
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

### Các điểm cần xác minh trước khi chốt hồ sơ nhóm

- Bốn dòng K1 dưới đây thiếu `nguon_loi`. Giữ trống đúng như file được cung cấp; chưa tự quy nguồn PL hoặc T. Đây là lượt Quang kiểm bài Dũng/L1, khác với lượt Trại kiểm bài Quang/L2 không phát hiện lỗi.
  - `s01f35 #4713`: E3.
  - `s01f35 #4713`: E2.
  - `s01f35 #4716`: E7.
  - `s01f45 #4761`: E7.
- Đã bổ sung đối chiếu `r1_L1_K1.csv` từ main ở mốc a4e00a8. Cả 8 ca E8 của Trại đều khớp chuyển occluded=0 ở K1 sang 1 ở K2. Đã đủ đầu vào T/K1 để đo khi ghép thêm K1 L3 từ nhánh huong và bản K1 L2 Trại xác nhận ở nhánh quang.
- File audit được cung cấp có 8 dòng K2, đều là E8. Nhận xét ban đầu về hộp chưa bao đủ xe/gương cần đối chiếu thêm nếu đã có sửa hình học ở lượt K2; chưa tự tạo thêm dòng E3.

Phần L2 của Quang vẫn giữ kết quả: Trại kiểm K1, chưa phát hiện lỗi; không thêm dòng lỗi L2 vào audit.

## Cập nhật số liệu nhóm sau khi bổ sung K1

- Bảng đo thử có 34 dòng ở `measurement_inputs/r1/audit_log_r1_trial.csv`; audit chung chính thức do Hùng tổng hợp từ các file cá nhân. Không gom bảng đo thử này lần nữa vào audit chung.
- Đã có đủ 10 snapshot T/K1 để đo vòng 1 qua các nhánh main/huong/quang; chưa đồng nghĩa toàn bộ hồ sơ hai vòng đã đầy đủ.
- Nguồn và chuẩn hóa CSV xem audit_sources_r1.json; kết quả hiện hành xem script_report.md và script_eval_r1.json. Báo cáo bàn giao chỉ dùng bản 7 luật trên main; số đo hiện hành ở script_eval_r1.json và flags_eval_r1.csv.
