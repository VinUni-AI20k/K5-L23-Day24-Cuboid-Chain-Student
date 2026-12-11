# Chuẩn bị vòng 2 · Trại

Người dùng đã xác nhận **vòng 2 giữ nguyên guideline đã dùng ở vòng 1**. Dùng `guideline_v0.md`, phạm vi 50 m và các quy tắc hiện có; không áp dụng các đề xuất thay đổi khác. Có thể bắt đầu các lượt vòng 2 khi có đúng đầu vào trước lượt. Việc giữ nguyên quy tắc không xác nhận đã thực hiện gán/kiểm vòng 2.

## Đầu vào và lượt làm của Trại

Lịch kỹ thuật `schedule_r2.csv` được sinh từ cùng danh sách 30 frame và thứ tự Dung, Quang, Trai, Huong, Hung. Giữ tác giả/frame, đổi K1/K2 theo quy tắc lab; nhóm rà lại khi chốt lịch vòng 2.

| Lượt Trại làm | Phần | Đầu vào trước lượt | Snapshot cần xuất sau lượt |
| --- | --- | --- | --- |
| Tác giả | L3 | Bản L3 sau K2 vòng 1 + guideline giữ nguyên | r2_L3_T.csv |
| K1 | Dũng/L1 | r2_L1_T.csv | r2_L1_K1.csv |
| K2 | Quang/L2 | r2_L2_K1.csv của Hương | r2_L2_K2.csv |

Mỗi lượt: mở đúng task trên máy tác giả → kiểm/sửa thật → Save → xuất CSV đúng tên → chạy cổng QC → xử lý cờ hoặc ghi lý do giữ → bàn giao. Lượt K1/K2 ghi từng lỗi thật vào audit vòng 2, có thêm co_bi_script_co. Không tạo dòng lỗi nếu không phát hiện lỗi.

Phần mục tiêu cá nhân đã chuẩn bị trong `member_report_Trai_v0.md`. Với guideline giữ nguyên, dùng hàng 50 m: 6/62 hộp E8 ở vòng 1, mục tiêu đề xuất giảm ít nhất 50%.

## Danh sách chuẩn bị từ L3 K2 vòng 1

Đã chạy bản 7 luật, profile conservative trên r1_L3_K2 trong 50 m: 59 hộp, 9 cờ theo luật. Xem `trai_pre_round2_flags_L3_K2.csv` và hash đầu vào trong `trai_round2_readiness.json`. Các cờ chưa được người kiểm xác nhận và không phải lỗi vòng 2.

## Cổng QC trước bàn giao

`qc_handoff.py` chỉ đọc snapshot và ghi cờ/cách xử lý; không sửa nhãn hoặc tự tạo audit lỗi. Với vòng 2 phải cung cấp đường dẫn guideline nhóm đã chốt sử dụng; trong trường hợp này dùng nguyên `guideline_v0.md`. Công cụ kiểm tên snapshot, vai trong lịch, frame, phạm vi và ghi hash để nối đúng phiên bản.

Ví dụ sau khi đã kiểm/sửa và xuất snapshot thật r2_L3_T (đổi đường dẫn dữ liệu nếu cần):

```powershell
py -3.13 -X utf8 ket-qua/qc_handoff.py ket-qua/snapshots/r2_L3_T.csv --round 2 --part L3 --stage T --member Trai --guideline ket-qua/guideline_v0.md --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --max-distance 50 --out-dir local/qc_handoff
```

Giữ --max-distance 50 theo guideline đang áp dụng. Bản 7 luật hiện có tiếp tục dùng để hỗ trợ rà soát; tham số phạm vi không tự thay ngưỡng hình học trong checks.py.

Hai lượt kiểm khác thay các tham số snapshot/part/stage tương ứng:

- Dũng: r2_L1_K1.csv, --part L1 --stage K1.
- Quang: r2_L2_K2.csv, --part L2 --stage K2.

Công cụ sinh ba file theo lượt: *_flags.csv, *_resolutions.csv, *_gate.json.

Trong resolutions.csv:

- `cho_kiem`: chưa chốt, cổng còn chờ.
- `giu`: người kiểm đã xem và giữ cờ; phải ghi lý do cụ thể.
- `da_sua`: sau khi sửa thật phải Save, xuất lại CSV và chạy lại. Nếu cùng cờ vẫn hiện, chỉ ghi da_sua không làm cổng đạt.

Các quyết định được nối bằng qc_run_sha256 với snapshot, dữ liệu, guideline, lịch, code và phạm vi của lần chạy. Nếu các đầu vào đổi, quyết định cũ không tự được coi là đã kiểm cho phiên bản mới. Chỉ cập nhật hash/quyết định sau khi đã kiểm lại ca tương ứng; có thể dùng thư mục output mới cho lần kiểm mới.

Mã thoát: 0 = cờ hiện tại đã được giải trình, 3 = còn cờ chờ kiểm, 2 = thiếu/sai đầu vào. ready_to_handoff chỉ nói cờ script đã được xử lý/giải trình; không phải quyết định Release hoặc xác nhận nhãn đúng theo Gold.

## Đo lại sau khi nhóm có đủ T/K1 vòng 2

```powershell
$env:PYTHONUTF8 = "1"
$env:QC_PROFILE = "conservative"
py -3.13 -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

Ghi tử số/mẫu số precision/recall, cờ đúng/nhầm đã xác minh và chỉ số E8 của Trại trước/sau cùng phạm vi. Nếu thiếu snapshot/audit thật, giữ trạng thái chưa chạy; không chép số vòng 1 sang vòng 2. Phụ trách guideline của nhóm ghi nhận rõ trong hồ sơ v1 rằng quy tắc kế thừa nguyên v0, không ghi các đề xuất chưa áp dụng thành thay đổi đã thực hiện.

## Bàn giao cuối phần cá nhân

- Gửi Hùng báo cáo cá nhân v0, mục tiêu đã chốt và kết quả v1 khi có.
- Gửi số luật, chỉ số script và ví dụ để Hùng ghép 5 slide.
- Tham gia kiểm hộp/quét frame theo phân công QC5 của Hương; kết quả phải ghi từ lượt kiểm thật.
- Làm Exit ticket và nộp link fork nhóm lên LMS theo Coach.

## Hướng dẫn thống nhất cả nhóm

Xem `qc_round2_handoff.md` cho lệnh chạy đủ tham số, lịch năm người, cách ghi co_bi_script_co và trạng thái bàn giao Script Engineer. Giữ profile conservative cho các lượt đo so sánh.

## Cập nhật lượt tác giả L3 vòng 2

Đã lưu task CVAT 53 từ K2 vòng 1, xuất `snapshots/r2_L3_T.csv` (59 hộp/6 frame) và chạy QC Conservative 50 m. Còn một cờ E3 được giữ có lý do; cổng `ready_to_handoff`, mã thoát 0. Hùng vẫn cần kiểm K1, xác nhận ca che khuất cây/hàng rào và các ca ưu tiên, rồi Hương kiểm K2. Chi tiết sửa đổi, đối chiếu ID và hạn chế: [r2_L3_T_handoff.md](r2_L3_T_handoff.md). Chưa có audit vòng 2 để tính cải thiện; main đã có r2_L1_K1 và r2_L2_K2 theo xác nhận giữ nguyên do Quang chuyển lại; lượt làm này chỉ xác minh trực tiếp L3, không ghi đè hai file đó. Cần nối hồ sơ bàn giao/QC đúng phiên bản cho các lượt đã có.

## Thay thế trạng thái cũ · 11/12/2026

Xác nhận hiện hành: nhóm dùng guideline v1. Đủ T/K1 toàn nhóm, đã chạy cờ R2; audit R2 chưa có. Snapshot L3 có K1/K2 nhưng K2 khai báo kiểm một phần. Hai lượt Trại L1 K1/L2 K2 có file nhưng còn 25 cờ local pending_review. Lịch và mô tả v0 ở trên là lịch sử; dùng `kiem-tra-hoan-thanh-Trai.md` và `member_report_Trai_v1.md` cho công việc tiếp theo.
