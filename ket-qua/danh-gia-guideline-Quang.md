# Đánh giá guideline sau audit vòng 1

Quang phụ trách tổng hợp. Nguồn đánh giá: `audit_log_r1.csv` do Hùng gộp trên main tại 3c4502c (audit được bổ sung ở f44e1a2), cùng `guideline_v0.md`, `cr_form.csv` và `guideline_v1.md`.

## Audit đang cho thấy gì?

Audit hiện có 67 dòng, gắn với 62 mã hộp/phát hiện theo phần việc và frame. Bản 58 dòng là bản trước khi Hùng bổ sung 9 dòng L2 K2. Không có dòng thiếu mã lỗi, mức hoặc nguồn; không trùng khóa vòng/phần/frame/ID/người kiểm/lượt/mã lỗi. Đây là kiểm tra hồ sơ, chưa phải kiểm chứng lại từng nhận xét trên camera.

| Mã | Nội dung | Số dòng | Tỷ trọng trong 67 dòng |
| --- | --- | ---: | ---: |
| E8 | Che khuất | 33 | 49,3% |
| E6 | Hộp ma | 9 | 13,4% |
| E3 | Kích thước | 6 | 9,0% |
| E2 | Đáy | 4 | 6,0% |
| E7 | Tâm | 4 | 6,0% |
| E1 | Hướng | 1 | 1,5% |
| E5 | Thiếu vật | 10 | 14,9% |

Tỷ lệ trên tính theo dòng audit, không phải tỷ lệ hộp sai của cả lô; một hộp có thể có nhiều lỗi. File có cả ca E3 Bus s03f45 #5067 ở ngoài 50 m, nên phải lọc phạm vi khi tính chỉ số nghiệm thu. Không cộng 67 dòng này với bảng đo thử 34 dòng vì có các ca trùng giữa hai nguồn.

Có 43 dòng ghi đã sửa và 24 dòng ghi chưa sửa. Cả 24 dòng chưa sửa nằm ở L4: 19 E8, 2 E6, 2 E2 và 1 E5. Không thể xem các lỗi này đã được xử lý chỉ vì đã sửa guideline.

## Audit L2 K1 và K2

K1 do Trại xác nhận đã kiểm 46 hộp và không phát hiện lỗi: không thêm dòng lỗi vào audit. Bằng chứng lượt không phát hiện lỗi ở review_notes_r1.md và audit_r1_Trai.md. K2 do Hương kiểm đã có 9 dòng E5 (3 nặng, 6 chính), tất cả ghi đã sửa. Chín frame/ID khớp đúng 9 hộp bổ sung trong K2 55 hộp so với K1 46 hộp. Vì vậy nhận xét thiếu audit L2 K2 chỉ đúng với bản cũ 58 dòng, không đúng với bản 67 dòng hiện tại.

## Guideline v0 cần làm rõ chỗ nào?

| Chủ đề | Đánh giá từ audit | Hành động cần có trong quy tắc vòng 2 |
| --- | --- | --- |
| Che khuất | V0 nói bật occluded khi bị che, nhưng chưa buộc ghi vật che/góc quan sát. Có 33 dòng E8, trong đó 19 dòng chưa sửa. | Ghi vật che và camera/view đã kiểm; phân biệt bị che với thưa điểm. Rà cả vật bị lan can, xe khác che vùng bánh/thân thấp. |
| Hộp ma | V0 yêu cầu xóa hộp thừa nhưng thiếu bước xác minh trước khi xóa. Có 9 dòng E6. | Trước khi xóa: kiểm camera và ít nhất hai góc LiDAR; ghi dấu hiệu không có vật thật. Ít điểm chưa đủ kết luận hộp ma. |
| Đáy và kích thước | Có 4 E2 và 6 E3. Ca s03f55 #5078 đổi chiều cao 3,12 thành 3,45 m; ca s01f35 #4713 có cả E2 và E3. | Ghi z tâm và h trước/sau, kiểm riêng đáy và nóc. Phân biệt dịch cả hộp với đổi chiều cao; kiểm lại Top/Side/Front sau khi sửa. |
| Thiếu vật | V0 đã yêu cầu rà vật thiếu nhưng chưa có dấu vết quét frame. Audit ghi thiếu xe máy có người lái tại s04f25, khoảng cách 14,816 m, chưa sửa. | Quét từng hướng camera/LiDAR, kể cả vùng chưa có hộp. Ghi frame và kết quả quét; E5 phải có mã phát hiện riêng thay vì gán nhầm ID hộp có sẵn. |
| Hướng đầu | V0 có yêu cầu xem camera, nhưng vẫn có E1 nặng s01f45 #4744: yaw đổi khoảng 174,77 độ. | Khi chốt hộp xe, xác nhận đầu/đuôi từ camera và so hướng +X cuboid; không suy đầu xe chỉ theo trục dài của cụm điểm. |

E5 gần xe và E1 ngược đầu cần ưu tiên vì mức nặng, dù số dòng ít hơn E8. Ca E5 đang nằm trên bản trước sửa, không tự suy thành quyết định QC5 của bản v1 chưa được khóa; cần sửa và kiểm lại. Nếu còn E5 nặng được xác minh ở lượt QC5 thì áp dụng Rework theo lab.

## Ba Change Request hiện tại có phù hợp không?

| Mã đề xuất | Đánh giá | Cần theo dõi ở vòng 2 |
| --- | --- | --- |
| DX-QUANG-01: kiểm chứng hộp ma | Phù hợp với 9 dòng E6. Nội dung v1 đã nêu camera và hai góc LiDAR. | Ca xóa hộp phải có dấu hiệu và frame/ID; kiểm lại 2 ca E6 L4 đang chưa sửa. |
| DX-QUANG-02: ghi căn cứ occluded | Ưu tiên cao nhất theo tần suất 33 dòng E8. V1 đã phân biệt che khuất và thưa điểm. | Kiểm đủ 19 ca E8 L4 chưa sửa; đo số ca E8 còn lại trên cùng bộ hộp trước/sau. |
| DX-QUANG-03: ghi z/h trước và sau | Phù hợp với E2/E3 cùng xuất hiện ở một số hộp. V1 đã yêu cầu kiểm cả đáy và nóc. | Rà lại 2 ca E2 L4 chưa sửa, ghi khoảng hở đáy theo mặt đường cục bộ; không tự coi thay đổi kích thước là sửa đúng. |

Ba đề xuất đã có Rule ID, bằng chứng, người duyệt Quang và changelog v1. Quang đã chuyển lại xác nhận cả nhóm thống nhất dùng v1; mốc triển khai cụ thể và đơn đổi yêu cầu của Coach (nếu có) chưa được cung cấp. Việc Quang chốt đề xuất không thay cho xác nhận từng ca nhãn của các người kiểm.

## Phần nên bổ sung trước khi bắt đầu vòng 2

1. **Quét frame tìm vật thiếu:** mỗi frame ghi người quét, các góc đã xem và có/không có phát hiện. Lấy ca E5 s04f25 làm ca kiểm lại bắt buộc. Đây là đề xuất bổ sung cho R-NHOM-07, chưa tự ghi vào nhóm đề xuất đã duyệt.
2. **Chốt đầu/đuôi:** lấy s01f45 #4744 làm ví dụ nội bộ, ghi dấu hiệu nhận ra đầu xe trên camera khi sửa hướng. Không đưa ảnh lab lên repo.
3. **Đo hiệu quả trên cùng đơn vị:** ghi số E8/E6/E2 còn tồn tại trên cùng bộ hộp/ca kiểm lại, kèm mẫu số. Chưa có kết quả vòng 2 thì chưa kết luận v1 đã làm giảm lỗi.

## Phần audit riêng của Quang

Audit tổng hợp chính thức có 14 dòng người kiểm Quang: 5 E3, 4 E7, 3 E6, 1 E2 và 1 E1. Đã đồng bộ đúng 14 dòng này sang `audit_log_r1_Quang.csv`, giữ nguyên mã lỗi/mức/nguồn do Hùng gộp. Bản cũ 21 ca thay đổi T/K1 đã được giữ ở local và lịch sử Git; không tính 21 thay đổi đó thành 21 lỗi, không gộp lại vào audit chính để tránh đếm hai lần.

**Kết luận:** v1 đã cụ thể hơn v0 ở che khuất, hộp ma và sửa đáy. Chưa đủ căn cứ nói guideline đã có hiệu quả trước khi xử lý 24 dòng chưa sửa và đo lại vòng 2. Việc cần làm ngay là chốt đầu vào, xử lý ca E5 nặng, rà các ca E8 còn lại và thống nhất cách ghi bằng chứng cho cả nhóm.
