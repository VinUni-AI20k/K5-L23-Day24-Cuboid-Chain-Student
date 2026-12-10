# Guideline v0 - Day 24 | Nhóm Nhỏ Nhỏ

**Phụ trách:** Doãn Thị Phương Thảo (B - Guideline Owner)

## 1. Phạm vi và lớp nhãn

- Chỉ kiểm vật thể trong bán kính ngang 50 m.
- Mỗi vật thể được gán bằng Cuboid Shape, không dùng Track.
- Đối chiếu ảnh camera và các góc nhìn LiDAR trước khi lưu.

| Lớp | Định nghĩa |
|---|---|
| Car | Ô tô con, sedan, SUV và xe chở khách cỡ nhỏ. |
| Truck | Xe tải, xe chuyên chở hàng hóa. |
| Bus | Xe buýt, xe khách cỡ lớn. |
| Pedestrian | Người đi bộ, đứng hoặc đang dắt xe. |
| Cyclist | Người đang ngồi điều khiển xe hai bánh. |

## 2. Quy tắc gán nhãn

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

## 3. Bảng mã lỗi

| Mã | Lỗi | Tiêu chí | Mức |
|---|---|---|---|
| E1 | Sai hướng | Lệch trên 30 độ; trên 90 độ là ngược đầu. | Chính/Nặng |
| E2 | Sai đáy z | Lơ lửng hoặc chìm quá 0,3 m. | Chính |
| E3 | Sai kích thước | Lệch quá 15% hoặc ngoài khoảng chuẩn. | Chính |
| E4 | Sai lớp | Nhầm lớp; Pedestrian và Cyclist nhầm nhau là lỗi nặng. | Chính/Nặng |
| E5 | Thiếu vật | Thiếu hộp trong 50 m; khoảng cách không quá 30 m là lỗi nặng. | Chính/Nặng |
| E6 | Hộp ma | Hộp không tương ứng với vật thể thật. | Chính |
| E7 | Lệch tâm | Tâm lệch rõ so với cụm điểm vật thể. | Chính |
| E8 | Sai che khuất | Thuộc tính occluded không đúng quy tắc. | Nhẹ |

## 4. Quy trình kiểm duyệt

Tác giả -> K1 -> K2. Sau mỗi lượt: lưu nhãn, xuất
snapshot CSV và ghi audit theo quy định của lượt kiểm.
Ca thiếu bằng chứng phải ghi chú để phân xử.
Mọi thay đổi guideline phải qua cr_form.csv và được Coach duyệt.
