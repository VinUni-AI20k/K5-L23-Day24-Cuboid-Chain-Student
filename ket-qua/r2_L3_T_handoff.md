# L3 vòng 2 · Bàn giao lượt tác giả của Trại

Đã thực hiện lượt T trên CVAT task **53 — day24-L3-trai-round2**, job 53, từ bản `snapshots/r1_L3_K2.csv`. Task 52 vòng 1 được giữ riêng và đã sao lưu trước khi làm. Nhóm xác nhận giữ guideline vòng 1: dùng nguyên `guideline_v0.md`, phạm vi tâm hộp ≤50 m. Đây là bản tác giả để Hùng kiểm K1 rồi Hương kiểm K2, chưa phải nghiệm thu hoặc Gold.

Mở trên máy Trại: <http://localhost:8080/tasks/53/jobs/53>. Đường dẫn localhost này chỉ dùng được trên máy đang chạy CVAT đó. Bản sao lưu đầy đủ nằm tại `local/round2_L3/L3_task53_round2_author_final.zip`; dữ liệu camera/LiDAR và ZIP không đưa lên Git.

## Kết quả đã lưu và xuất

`snapshots/r2_L3_T.csv` có **59 cuboid, 6 frame**, xuất từ bản sao lưu CVAT sau khi lưu sửa. Toàn bộ 59 hình học đầy đủ độ chính xác được đối chiếu với ID máy chủ từ lượt GET đã đăng nhập. Không dùng bản Datumaro làm tròn 2 chữ số hoặc ID tự đặt. Nguồn và hash xem `r2_L3_T_provenance.json`.

| Frame | Số hộp |
| --- | ---: |
| s03f05 | 11 |
| s03f15 | 18 |
| s03f25 | 5 |
| s03f35 | 5 |
| s03f45 | 10 |
| s03f55 | 10 |

Lớp sau sửa: Car 41, Truck 4, Bus 2, Cyclist 10, Pedestrian 2. Mỗi hộp được đối chiếu qua ảnh camera chiếu cuboid, BEV và mặt bên; đã xem thêm 6 ảnh tổng quan đủ 7 camera để rà cảnh. Hồ sơ quan sát do Codex hỗ trợ Trại, chưa có ký duyệt độc lập của nhóm.

| Sửa so với đầu vào K2 vòng 1 | Số thay đổi | Căn cứ |
| --- | ---: | --- |
| `occluded` 0 → 1 | 15 | Xe/người gần hơn, dải cây hoặc hàng rào che một phần vật |
| Car → Truck | 2 | Van có quảng cáo dịch vụ chở hàng; áp dụng R-NHOM-05 |
| Đảo hướng đầu xe 180° | 2 | Camera thấy đuôi xe phía trước ego; sửa yaw của K2 #3575 và #3593 |
| Bỏ hộp ngoài phạm vi | 2 | K2 #3580 ở 59,345 m và #3596 ở 65,083 m |

Đây là **21 thay đổi trường/phạm vi**, không phải số lỗi do K1 xác nhận. Xem từng hộp và giá trị trước/sau trong `r2_L3_T_changes.csv`. Tâm và kích thước của 59 hộp giữ lại không đổi so với K2. ID thay đổi vì task vòng 2 riêng và lần cập nhật hướng qua biểu mẫu REST của CVAT cấp ID mới; dùng `r2_L3_T_id_map.csv` nối đúng ID K2 cũ với ID T vòng 2.

## QC trước bàn giao

Đã chạy đủ 7 luật, profile `conservative`, phạm vi 50 m trên dữ liệu VF thật. Kết quả lưu trong `qc_handoff/r2_L3_T/`:

- 59 hộp được chạy; 1 cờ duy nhất: **s03f35 #5464, E3/R_SIZE**.
- Giữ hộp sau khi xem lại người mang túi và ảnh chiếu cụm điểm. Các điểm vượt hộp có phần thuộc nền phía sau; không có căn cứ nới hộp theo toàn bộ cụm. Đây là cùng hình học với R1 #5056/#5363 trong hồ sơ `FP-L3-5056`; `occluded` được sửa riêng thành 1.
- Bảng giải trình mang đúng `qc_run_sha256` của bản CSV này. Chạy lại trả mã 0, `ready_to_handoff`, không còn cờ chưa giải trình.
- `ready_to_handoff` chỉ xác nhận cờ script đã có cách xử lý. Hùng vẫn phải xác nhận ca E3, độ khít, lớp, hướng, thiếu/thừa vật và thuộc tính trong lượt K1.

```powershell
py -3.13 -X utf8 ket-qua/qc_handoff.py ket-qua/snapshots/r2_L3_T.csv --round 2 --part L3 --stage T --member Trai --schedule ket-qua/schedule_r2.csv --guideline ket-qua/guideline_v0.md --profile conservative --max-distance 50 --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --out-dir local/qc_handoff/r2_L3_T --resolutions ket-qua/qc_handoff/r2_L3_T/r2_L3_T_resolutions.csv
```

Hash cổng gồm byte thực tế của code/dữ liệu/guideline/lịch/CSV; khác kiểu xuống dòng của code giữa các máy có thể tạo lần chạy khác. Khi hash khác, người kiểm phải đối chiếu lại ca và ghi quyết định cho đúng lần chạy, không chỉ chép hash để bỏ qua kiểm tra.

## Các ca ưu tiên Hùng kiểm K1

- **s03f25 K2 #3577/#3578 → T #5459/#5458:** đã bật che khuất vì dải cây che phần thân. Trong audit vòng 1 có các ca tại frame này được tắt che khuất. Cần nhóm xác nhận lại cách áp dụng R-NHOM-01 đối với cây/hàng rào; không coi quyết định lần này là đã được K1 đồng ý.
- **s03f15 K2 #3568 → T #5443:** nhóm nhiều người/xe, có chồng che; kiểm lại phân tách vật và `occluded`.
- **s03f15 K2 #3567/#3572 → T #5453/#5456:** kiểm lại độ bao đủ người và xe ở các hộp nhỏ/thưa điểm. Lượt này giữ hình học đầu vào do chưa có căn cứ chắc để nới hoặc phân lại vật.
- **s03f35 T #5464:** xác nhận lý do giữ E3; ảnh chiếu điểm chi tiết còn lưu cục bộ. Kết luận của Codex không thay ký duyệt của nhóm.
- **Van T #5431/#5444:** kiểm lại công năng chở hàng làm căn cứ đổi Truck. Các ca occluded do hàng rào/cây, gồm #5471/#5472/#5477/#5485, cũng cần so trực tiếp với guideline nhóm.

Danh mục 59 ca, đường dẫn và hash camera/LiDAR xem `r2_L3_T_review_evidence.json`. Không đưa ảnh VF lên kho công khai.

## Bước sau lượt T

Hùng nhận đúng bản T này → kiểm/sửa thật → ghi audit K1 trên ID của bản T trước sửa → Save và xuất `r2_L3_K1.csv`. Hương tiếp tục K2 sau đó. Nếu ID đổi, giữ bảng nối có bằng chứng. Không biến bảng tự sửa của tác giả thành audit lỗi đã được người kiểm xác nhận.

Chưa có audit K1 L3 vòng 2, nên **chưa tính tỷ lệ E8 cải thiện hoặc Precision/Recall vòng 2**. Việc số cờ script giảm từ 9 trên đầu vào K2 xuống 1 trên bản T không phải số đo giảm lỗi thật. Hai lượt kiểm khác của Trại (`r2_L1_K1`, `r2_L2_K2`) không được thực hiện lại trong lượt này. Khi đồng bộ Git đã thấy các file đó trên main; báo cáo Quang ghi nhận xác nhận giữ nguyên do Quang chuyển lại. Giữ rõ nguồn xác nhận này, không tự kết luận hai lượt chưa làm chỉ vì hồ sơ Trại cũ chưa cập nhật.

## Cập nhật 11/12/2026 · guideline v1 và trạng thái nhóm

Trại đã trực tiếp xác nhận nhóm chốt v1. Đã chạy lại cổng trên cùng CSV T và cùng dữ liệu, đối chiếu cùng hình học s03f35 #5464; giữ E3 có lý do. Cổng hiện hành: `qc_handoff/r2_L3_T_v1/`, ready_to_handoff, 0 cờ chưa giải trình. Bản v0 phía trên giữ lịch sử, không dùng làm xác nhận v1. Main hiện có K1 và K2 L3; hồ sơ `r2_L3_K2_handoff.md` ghi rõ K2 mới kiểm một phần, nên các mục chưa kiểm vẫn cần hoàn tất. Việc còn lại xem `kiem-tra-hoan-thanh-Trai.md`.
