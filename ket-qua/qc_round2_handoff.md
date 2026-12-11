# Bàn giao script QC thống nhất cho vòng 2

Người bàn giao: Trại. Ngày: 2026-12-10. Áp dụng cho Dũng, Quang, Trại, Hương và Hùng.

## Bộ mã dùng chung

- `ket-qua/checks.py`: giữ nguyên 7 luật trên main, SHA256 blob Git `4abefdefba71ff2a5cd34c9936985a6f56c34f1ce4a7b5d3c6f6a862553b64ad`.
- `ket-qua/qc_handoff.py`: chạy QC, ghi số cờ và bảng xử lý trước khi chuyền. Công cụ dùng được cho cả năm người qua `--member`, không chỉ Trại.
- `scripts/script_eval.py`: đo lại trên các snapshot trước sửa T/K1 và audit vòng 2 sau khi nhóm đủ đầu vào.
- Profile thống nhất: **conservative**. Phạm vi **50 m**. Theo xác nhận của Trại, dùng nguyên quy tắc vòng 1 tại `guideline_v0.md`; các đề xuất đổi quy tắc khác chưa được áp dụng trong gói này.

Bản hướng dẫn và phân tích bổ sung nằm trên nhánh `trai` để nhóm review/merge. Mỗi người cập nhật cùng một commit đã được nhóm duyệt trước khi dùng. Không tạo mỗi người một bản `checks.py` hoặc tự đổi profile/ngưỡng giữa hai vòng. Hash trong gate ghi theo byte file checkout thực tế; hash mã trong manifest vòng 1 ghi theo blob Git, có thể khác do CRLF/LF trên Windows.

Môi trường tối thiểu: Python 3.11+ và NumPy theo `requirements.txt`. Máy Trại đã chạy bằng Python 3.13. Các lệnh dưới dùng `py -3.13`; máy khác thay bằng trình Python của môi trường đã cài đúng thư viện. Đổi `$dataVF` theo nơi lưu dữ liệu trên máy, không tải dữ liệu VF lên Git.

## Lịch vòng 2

| Phần | Tác giả | K1 | K2 |
| --- | --- | --- | --- |
| L1 | Dung | Trai | Quang |
| L2 | Quang | Huong | Trai |
| L3 | Trai | Hung | Huong |
| L4 | Huong | Dung | Hung |
| L5 | Hung | Quang | Dung |

Tên không dấu trong bảng là giá trị truyền cho `--member`. Dùng `schedule_r2.csv` cho đúng vai/frame. Trước lượt kiểm, lưu đúng snapshot người kiểm thực sự nhận được; không dùng bản sau sửa để hỏi cờ có bắt được lỗi trước sửa hay không.

## Chạy trước mỗi lần bàn giao

Ví dụ tác giả Trại vừa Save và xuất snapshot thật `r2_L3_T.csv`:

```powershell
$dataVF = "D:\VinUni-AI in Action\Lab14\Data-VF"
$env:QC_PROFILE = "conservative"
py -3.13 -X utf8 ket-qua/qc_handoff.py ket-qua/snapshots/r2_L3_T.csv --round 2 --part L3 --stage T --member Trai --schedule ket-qua/schedule_r2.csv --guideline ket-qua/guideline_v0.md --profile conservative --max-distance 50 --data-vf $dataVF --out-dir local/qc_handoff/r2_L3_T
```

Các lượt khác thay tên snapshot, part, stage, member và thư mục output theo bảng vai. Ví dụ Dũng chạy `r2_L1_T.csv`, part L1, stage T, member Dung; Hương chạy `r2_L2_K1.csv`, part L2, stage K1, member Huong. Không chép snapshot vòng 1 rồi đổi tên để tạo kết quả vòng 2.

Công cụ sinh `*_flags.csv`, `*_resolutions.csv`, `*_gate.json`. Gate ghi số hộp, số cờ duy nhất, cờ theo luật, số cờ chưa xử lý và hash code/snapshot/dữ liệu/lịch/guideline.

1. Mở từng cờ trong đúng task/frame và đối chiếu camera/LiDAR.
2. Nếu nhãn sai, sửa trong CVAT, Save, xuất lại snapshot cùng lượt rồi chạy lại. Trạng thái `da_sua` trong bảng không đủ làm gate đạt nếu cờ vẫn xuất hiện.
3. Nếu giữ nguyên nhãn sau kiểm, ghi `giu` cùng lý do cụ thể trong `*_resolutions.csv` của lần chạy đó. Giữ nguyên `qc_run_sha256` và khóa cờ do công cụ sinh, không tự cập nhật hash để bỏ qua kiểm tra khi đầu vào đã đổi.
4. Chạy lại với cùng thư mục output để đọc quyết định đã lưu. Nếu đầu vào đổi, dùng output mới và kiểm lại các cờ tương ứng. Bàn giao snapshot thực tế cùng bảng giải trình và gate.

Mã thoát 3 là còn cờ chờ xử lý, 2 là thiếu/sai đầu vào, 0 là cờ hiện tại đã được giải trình. `ready_to_handoff` không thay lượt kiểm K1/K2 hoặc quyết định nghiệm thu.

## Ghi audit vòng 2 và co_bi_script_co

Audit dùng mẫu `templates/audit_log_r2.csv`. Chỉ ghi lỗi người kiểm thực sự phát hiện và xác nhận. Nếu không thấy lỗi, ghi kết quả kiểm trong ghi chú bàn giao, không tạo dòng lỗi giả.

- Lỗi K1 phát hiện: kiểm cờ trên bản **T** trước K1 sửa, `luot=2`.
- Lỗi K2 phát hiện: kiểm cờ trên bản **K1** trước K2 sửa, `luot=3`.
- Trong gói bàn giao này dùng `co`/`khong` cho `co_bi_script_co`: ghi `co` khi cờ có cùng frame, ID và mã lỗi trên đúng bản đầu vào, `khong` khi không có. Lưu bằng chứng bảng cờ/gate của phiên bản đó. Không chỉ khớp ID mà bỏ qua mã lỗi.
- Khi ID thay đổi giữa các task, ghi bảng đối chiếu có bằng chứng; không đo bằng ID suy đoán. E5 thiếu vật không có ID cuboid thật thì ghi mã phát hiện và giải thích trong ghi chú.

Nếu cờ còn sau sửa nhưng người kiểm xác nhận nhãn hiện tại đúng, ghi lý do giữ cờ. Không sửa audit cũ để làm chỉ số đẹp hơn.

## Đo sau khi có dữ liệu thật vòng 2

Cần đủ 10 snapshot T/K1 của L1–L5, audit nhóm vòng 2 Hùng tổng hợp và đúng lịch. Rà một bản duy nhất cho mỗi snapshot; không ghép hai bản ID của cùng cảnh như vấn đề L2 K1 vòng 1.

```powershell
$env:QC_PROFILE = "conservative"
py -3.13 -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf $dataVF --round 2 --flags-out ket-qua/flags_eval_r2.csv --out ket-qua/script_eval_r2.json
```

So sánh cùng profile, phạm vi và khóa lỗi giữa hai vòng. Nêu số hộp, dòng audit ngoài mẫu và thay đổi người kiểm. Lỗi chưa có audit tương ứng không mặc định là FP. Phân tích vòng 1 hiện có: TP theo audit 23, FN theo audit 33, cờ chưa khớp 138, precision tối thiểu 14,29%, recall theo audit có cuboid 41,07%. Xem `script_report.md` và các bảng `qc_*_r1.csv`.

## Trạng thái phần việc Script Engineer

| Đầu việc trong phân công | Trạng thái và bằng chứng |
| --- | --- |
| Nhận audit/snapshot từ nhóm | Đã nhận audit chính thức cập nhật 67 dòng từ main. Có đủ T/K1 để đo, L2 K1 dùng bản task 52 đúng lượt đã kiểm. |
| Chạy L1–L5 | Đã chạy 10 snapshot, 30 frame, 729 lượt hộp trong 50 m. |
| Phân tích TP/FP/FN, Precision/Recall | Đã có bảng theo phần và 33 FN. Đã xem 138 cờ theo 83 ca: 4 FP E3, 87 cờ có cơ sở giữ, 47 chưa đủ bằng chứng; chờ nhóm ký duyệt lượt kiểm mới. |
| Báo cáo thuật toán/hạn chế | Đã có `script_report.md`, ví dụ thật/tự tạo, ngưỡng và giới hạn từng luật. |
| Bàn giao QC dùng ở vòng 2 | Bộ mã/hướng dẫn đã chuẩn bị trên trai; chờ nhóm review/merge và từng người chạy trên snapshot vòng 2 thật. Chưa tuyên bố nhóm đã tích hợp xong. |

Bước trực tiếp: nhóm review/merge gói này, chốt một bản K1 L2 duy nhất, các thành viên dùng lệnh QC trước chuyền. Lượt đối chiếu FP đã ghi trong `fp_review_r1.md`; nhóm kiểm lại hai ca FP và chốt các trường hợp còn mơ hồ. Không cần đổi 7 luật để merge bản hỗ trợ QC. Chưa có dữ liệu vòng 2 thì để trống kết quả vòng 2.

Đã kiểm tra bộ mã bàn giao bằng 27/27 kiểm thử có sẵn, bao gồm việc chặn sai người kiểm, thiếu guideline, đầu vào đổi phiên bản và cờ chưa có giải trình. Kiểm thử không thay lượt kiểm/sửa trên dữ liệu vòng 2 thực tế.

Bộ hồ sơ review và nội dung gửi nhóm trưởng xem `review_request_QC.md`. Script `review_fp_examples.py` tái hiện hai ca FP bằng dữ liệu lớp, không thay quyết định của người kiểm.

## Mốc hiện hành 11/12/2026

Nhóm đã chốt guideline v1 theo xác nhận trực tiếp của Trại. Các lượt mới dùng `--guideline ket-qua/guideline_v1.md`; lệnh dùng v0 ở phần trước là lịch sử. Main đã đủ 10/10 T/K1 vòng 2 và 14/15 snapshot T/K1/K2, còn thiếu L4 K2. Đã quét toàn bộ 10 T/K1: 72 cờ/718 lượt hộp; audit R2 còn trống nên chưa chốt chất lượng. R1 đã cập nhật 67 audit, 10 E5 báo riêng. Xem `script_report.md`, `qc_group_status_r2.json`. Không cần viết lại luật để bắt đầu đánh giá; chỉ dùng audit đã xác nhận và đúng bản trước sửa.
