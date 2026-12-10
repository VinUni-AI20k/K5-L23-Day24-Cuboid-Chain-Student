# Guideline v1 — Day 24 | Nhóm Nhỏ Nhỏ

**Phụ trách:** Doãn Thị Phương Thảo (B — Guideline Owner)  
**Ngày:** 10/12/2026  
**Trạng thái:** DỰ THẢO — chờ Coach duyệt CR và xác nhận đơn đổi yêu cầu.  
**Căn cứ:** guideline_v0.md, cr_form.csv, snapshot r1_L2_T.csv, mục T5–T6, 8.4 và 9.2 của Lab Day 24.

> Các quy tắc đang áp dụng vẫn là v0. Nội dung đề xuất và hai phương án khách hàng ở cuối tài liệu chưa có hiệu lực. Không dùng bản dự thảo này để xác nhận vòng 2 đã hoàn tất.

## 1. Phạm vi và lớp nhãn (giữ nguyên v0)

- Chỉ kiểm vật thể trong bán kính ngang 50 m theo tâm hộp: r = √(x² + y²).
- Mỗi vật thể được gán bằng Cuboid Shape, không dùng Track.
- Đối chiếu ảnh camera và các góc nhìn LiDAR trước khi lưu.

| Lớp | Định nghĩa |
|---|---|
| Car | Ô tô con, sedan, SUV và xe chở khách cỡ nhỏ. |
| Truck | Xe tải, xe chuyên chở hàng hóa. |
| Bus | Xe buýt, xe khách cỡ lớn. |
| Pedestrian | Người đi bộ, đứng hoặc đang dắt xe. |
| Cyclist | Người đang ngồi điều khiển xe hai bánh. |

## 2. Quy tắc gán nhãn đang áp dụng

| Rule ID | Chủ đề | Quy tắc và tiêu chí |
|---|---|---|
| R-NNN-01 | Che khuất | Ước lượng phần vật thể bị che theo ngưỡng 15–20% của Day 13 để xác định occluded. Cuboid bao kích thước toàn vật thể có thể suy ra từ bằng chứng. |
| R-NNN-02 | Thưa điểm | Hộp có dưới 5 điểm LiDAR phải kiểm lại bằng camera và các view. Không tự động xóa nếu vật thể thật vẫn nhìn rõ. |
| R-NNN-03 | Hướng đầu | Hướng cuboid phải trùng hướng đầu vật thể. Sai lệch tối đa 30 độ; lệch trên 90 độ là lỗi nặng. |
| R-NNN-04 | Đáy hộp | Đáy cuboid phải chạm mặt đường tại vị trí vật thể. Sai lệch tuyệt đối không quá 0,3 m. |
| R-NNN-05 | Car/Truck | Phân loại dựa trên kết cấu và chức năng, không chỉ kích thước. Bán tải có thùng hàng hở đề xuất Truck; van chở khách đề xuất Car, van chuyên chở hàng đề xuất Truck. Kiểm 100% ca giáp ranh bằng camera và đối chiếu quy chuẩn Day 13. |
| R-NNN-06 | Kích thước | Cuboid ôm sát vật thể, sai lệch từng chiều không quá 15%; đối chiếu Bảng 4.3 của Day 13. |
| R-NNN-07 | Độ đầy đủ | Không bỏ sót vật đủ điều kiện trong 50 m; không tạo hộp ma hoặc hộp trùng. Kiểm toàn bộ frame trước khi lưu. |
| R-NNN-08 | Tâm hộp | Tâm cuboid phải khớp cụm điểm vật thể. Lệch rõ trên 0,3 m là dấu hiệu cần kiểm và chỉnh lại. |

## 3. Bảng mã lỗi (giữ nguyên v0)

| Mã | Lỗi | Tiêu chí | Mức |
|---|---|---|---|
| E1 | Sai hướng | Lệch trên 30 độ; trên 90 độ là ngược đầu. | Chính/Nặng |
| E2 | Sai đáy z | Lơ lửng hoặc chìm quá 0,3 m. | Chính |
| E3 | Sai kích thước | Lệch quá 15% hoặc ngoài khoảng chuẩn. | Chính |
| E4 | Sai lớp | Nhầm lớp; Pedestrian và Cyclist nhầm nhau là lỗi nặng. | Chính/Nặng |
| E5 | Thiếu vật | Thiếu hộp đủ điều kiện trong 50 m; khoảng cách không quá 30 m là lỗi nặng. | Chính/Nặng |
| E6 | Hộp ma | Hộp không tương ứng với vật thể thật. | Chính |
| E7 | Lệch tâm | Tâm lệch rõ so với cụm điểm vật thể. | Chính |
| E8 | Sai che khuất | Thuộc tính occluded không đúng quy tắc. | Nhẹ |

Không tự gán mã E9/E10 cho vi phạm phạm vi hoặc ca khác nếu nhóm và Coach chưa chốt.

## 4. Quy trình kiểm duyệt vòng 2 (T6)

- Bắt đầu từ snapshot K2 vòng 1 của từng phần việc; giữ nguyên các snapshot trước đó.
- Tác giả → K1 → K2; giữ tác giả và frame, đổi K1/K2 so với vòng 1 theo schedule_r2.csv.
- Trước mỗi lần bàn giao, chạy checks.py trên nhãn vừa sửa. Xác minh cờ bằng camera/LiDAR, sửa lỗi thật hoặc ghi rõ lý do giữ cờ. Không bàn giao khi chưa qua cổng QC.
- Sau mỗi lượt, lưu nhãn và xuất snapshot r2_L<k>_T.csv, r2_L<k>_K1.csv hoặc r2_L<k>_K2.csv tương ứng.
- Nhật ký audit_log_r2.csv có thêm cột co_bi_script_co theo mẫu lab. Mỗi dòng là một lỗi thực tế; không coi mọi cờ QC là lỗi đã xác nhận.
- Ca mơ hồ do CR chờ duyệt vẫn áp dụng v0; nếu được lấy mẫu QC, ghi ambiguous_pending=yes.

## 5. Changelog / đề xuất đổi quy tắc — chưa có hiệu lực

| Mã CR | Rule ID | Nội dung đề xuất | Bằng chứng sơ bộ | Trạng thái |
|---|---|---|---|---|
| ĐX-01 | R-NNN-06 | Chạy R_SIZE trên 100% hộp trong phạm vi hiện hành trước khi bàn giao; đối chiếu mọi cờ bằng camera và LiDAR. Ghi số đo và lý do nếu giữ. | L2: 4 cảnh báo kích thước trong 80 hộp thuộc 50 m (#1956, #1959, #1891, #1929). Chưa xác minh đầy đủ. | cho_duyet |
| ĐX-02 | R-NNN-07 | Tính r = √(x² + y²) cho toàn bộ hộp; kiểm tra trước khi loại hộp ngoài phạm vi hiện hành. Mục tiêu: 0 hộp ngoài phạm vi. | L2: 1/81 hộp ngoài 50 m; s01f08 #1958, r ≈ 52,66 m. | cho_duyet |
| ĐX-03 | R-NNN-02 | Kiểm 100% hộp dưới 5 điểm hoặc có tâm cách gốc LiDAR không quá 1 m; phân biệt vật thật, ego và hộp ma bằng camera/LiDAR, ghi số điểm và khoảng cách. Chỉ ghi E6 khi xác nhận không có vật thật. | L2: s01f11 #1938 gần gốc LiDAR, r ≈ 0,68 m; nghi vấn, chưa xác nhận E6. | cho_duyet |

Nguồn hiện tại: kiểm tra sơ bộ snapshot L2, chưa có audit_log_r1.csv tổng hợp và script_report.md. Chưa chứng minh lỗi lặp lại trên toàn nhóm. Cần bổ sung số liệu từ audit trước khi chốt CR.

## 6. Đơn đổi yêu cầu của khách hàng — chờ Coach xác nhận

**Chỉ chọn đúng một đơn được Coach công bố. Hai phương án sau là nội dung chuẩn bị, không phải quy tắc đang áp dụng.**

### Nếu Coach chọn đơn A

- Phạm vi mới: r ≤ 30 m. Cập nhật mục 1, R-NNN-07, E5 và luật kiểm phạm vi tương ứng; không đánh lỗi thiếu hộp đối với vật ngoài phạm vi mới.
- R-NNN-06/E3: dung sai từng chiều ±5% đối với Car, Truck, Bus; ±10% đối với Pedestrian, Cyclist; bắt buộc đo và đối chiếu kích thước tham chiếu/bằng chứng vật thể.
- A cập nhật R_SIZE và ngưỡng phạm vi trong script; ghi số hộp trong 30 m trước và sau để thảo luận ca bị loại. Ghi mã CR/đơn đổi yêu cầu và ngày hiệu lực trong changelog.

### Nếu Coach chọn đơn B

- Cyclist tách thành hai cuboid: hộp người và hộp xe, thay vì một hộp bao cả hai. Chỉ triển khai khi Coach đã xác nhận CVAT hỗ trợ và chốt cách dùng nhãn/thuộc tính liên kết; không tự tạo lớp mới.
- Giữ phạm vi 50 m và dung sai v0, trừ CR khác được duyệt. Cập nhật định nghĩa Cyclist, quy tắc độ đầy đủ, mã lỗi liên quan và script theo hướng dẫn của Coach.

## 7. Xác nhận phát hành

- Đề xuất được duyệt: chưa xác nhận.
- Người duyệt: chưa xác nhận.
- Đơn khách hàng: chưa xác nhận.
- Ngày hiệu lực: chưa xác nhận.
- Khi chốt: cập nhật trạng thái và người duyệt trong cr_form.csv, bổ sung bằng chứng audit, chuyển đúng các quy tắc được duyệt vào mục 1–3, ghi thay đổi có mã CR trong changelog, bỏ phương án không chọn và cập nhật trạng thái phát hành. Không sửa guideline_v0.md.
