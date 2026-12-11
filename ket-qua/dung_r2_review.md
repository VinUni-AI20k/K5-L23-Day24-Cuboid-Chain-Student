# Nhật ký QC vòng 2 của Dũng

## Phạm vi review

Đối chiếu hồ sơ local, frame/ID, lịch vòng 2, guideline v1 và chạy lại script trên dữ liệu VF. Không thao tác CVAT, không sửa tọa độ/kích thước/yaw/occluded, không xuất mới từ CVAT. Chưa thực hiện review camera và các góc LiDAR độc lập cho từng cờ hoặc toàn bộ cuboid. Snapshot K1 L4 được sao chép nguyên byte từ T (82 hộp, 6 frame), theo quyết định giữ nguyên trong hồ sơ bàn giao Hương. Đây là bản giữ nguyên có nguồn, chưa phải chứng nhận review trực quan K1 đã hoàn tất.

## Ba lượt cá nhân

| Lượt | Nguồn QC | Hộp | Cờ | Căn cứ giữ nguyên |
| --- | --- | ---: | ---: | --- |
| T L1 | r1_L1_K2.csv, trùng r2_L1_T.csv | 97 | 19 (E3: 1, E8: 18) | Dũng quyết định giữ nguyên trong chat, commit 8d6c7f8. Không có xác minh riêng 19 cờ. |
| K2 L5 | r2_L5_K1.csv | 68 | 2 (E2: 1, E3: 1) | Dũng ghi nhận giữ nguyên trong chat; commit d4aa15e trên nhánh feat/dung-r2-L5-K2 giữ cùng dữ liệu. K2 chưa có trong main hiện tại. |
| K1 L4 | r2_L4_T.csv | 82 | 8 (E2: 5, E6: 1, E8: 2) | resolutions của Hương ghi giu cho đủ 8 cờ, đúng frame/ID/mã/luật và hash snapshot. K1 kế thừa quyết định T, chưa có quyết định trực quan riêng của Dũng. |

29 cờ trên 27 hộp: E2: 6, E3: 2, E6: 1, E8: 20. Cả 29 vẫn chưa được xác minh độc lập trong lượt này. Số lỗi thực tế chưa xác định; số chỉnh sửa trong lượt xử lý hồ sơ này là 0. Không diễn giải 0 dòng audit thành 0 lỗi trong dữ liệu, không tính precision/recall hoặc mức cải thiện từ các cờ chưa xác minh.

## Giới hạn nguồn và việc còn lại

- Kết quả chạy lại script khớp toàn bộ 29 cờ local theo bộ frame/ID/mã/luật. Chi tiết từng cờ, nguồn quyết định và bước xác minh tiếp ở dung_r2_qc_review.csv; hash và kết quả lệnh ở dung_r2_review_manifest.json.
- Hash snapshot T L4 khớp gate đã lưu. Hash byte của guideline, lịch và checks hiện tại khác hash ghi trong gate T. Không tái sử dụng trạng thái ready_to_handoff của gate cũ như xác nhận cho lượt K1; manifest lưu cả hai bộ hash. Script hiện tại đã được chạy lại trên snapshot nguyên trạng.
- E2 L4 chưa có nhận xét riêng chứng minh đáy chạm đường. E8 chưa có xác nhận riêng về vật che. Hương ghi nhìn thấy vật #4873 trên ảnh và point cloud khoảng 10%, đề xuất bật occluded nhưng CHƯA sửa. Giữ nguyên cả thuộc tính; cần xác minh trên máy tác giả, không tự xóa hộp E6 vì ít điểm.
- K1 L4 cần Dũng hoàn tất kiểm trực quan theo guideline trước khi xác nhận hoàn tất review; Hùng/K2 cần nhận kèm các cờ còn mở. Không xác nhận Release/Gold/QC5.
- Audit cá nhân audit_log_r2_Dung.csv dùng đúng 14 cột template và chỉ có header: chưa có lỗi được xác nhận đủ căn cứ để ghi. Cờ chưa xác minh nằm ở nhật ký QC riêng, không điền lỗi giả hoặc lượt T=1 vào schema chỉ nhận lượt kiểm 2/3. Không sửa audit_log_r2.csv tổng hợp của Hùng.
- L5 K2 chưa có trong HEAD main dù chat trước ghi đã merge. Không đổi nhánh, cherry-pick hoặc tạo lại snapshot ngoài phạm vi yêu cầu. Nguồn đối chiếu nhánh đã được kiểm tra nhưng không thay thế file hiện có trên main.

## Nguồn quyết định trong chat

Chat 6b1a0e9e-e694-83ec-b7be-ed809a818507: user turn 88b41cca-0b77-45bb-9f59-8d49a9fe34b1 xác nhận giữ nguyên L1; user turn 13a8325e-aef0-409d-a81d-9c43cdb12fdc ghi nhận L5. L4 dựa trên quyết định giu trong local repository của Hương, không dựa trên đề xuất có điều kiện của trợ lý trong chat. Nội dung quan sát của Hương được dẫn nguồn, không nhận là quan sát mới của Dũng.

## Cập nhật sau khi hoàn thành vòng 2

- Snapshot r2_L5_K2.csv đã được tích hợp vào main.
- Snapshot r2_L4_K1.csv và hồ sơ QC cá nhân đã được merge.
- Audit tổng hợp vòng 2 hiện có 8 bản ghi của Hùng.
- Trong đó, 7 lỗi thuộc lượt K2 L4 khớp với 7 cảnh báo
  đã xuất hiện tại lượt K1 L4 của Dũng.

| Frame | Box ID | Mã lỗi được K2 ghi nhận |
| --- | --- | --- |
| s04f05 | 4823 | E2 |
| s04f05 | 4828 | E2 |
| s04f05 | 4847 | E8 |
| s04f15 | 4861 | E8 |
| s04f15 | 4873 | E6 |
| s04f25 | 4890 | E2 |
| s04f55 | 4939 | E2 |

Kết quả đối chiếu:

- 7/8 cảnh báo K1 L4 khớp lỗi do K2 ghi nhận.
- Tỷ lệ lỗi bỏ lọt: 7/82 cuboid, tương đương
  0,85 lỗi/10 cuboid.
- Cảnh báo E2 bổ sung của box 4873 không có bản ghi
  lỗi E2 tương ứng trong audit K2.
- Không kết luận các cảnh báo còn lại là false positive
  khi chưa có đủ bằng chứng xác minh.
- Giữ nguyên audit cá nhân vì các lỗi trên được xác
  nhận và ghi nhận bởi Hùng tại lượt K2.

Nguồn đối chiếu:
- audit_log_r2.csv
- member_report_v1.md
- dung_r2_qc_review.csv

Thông tin về trạng thái main trong phần nhật ký ban đầu
là trạng thái tại thời điểm lập hồ sơ, đã được thay thế
bằng trạng thái cập nhật ở mục này.
