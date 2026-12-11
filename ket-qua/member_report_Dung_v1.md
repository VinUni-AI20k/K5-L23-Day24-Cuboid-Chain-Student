# Báo cáo tự đánh giá v1 – Nguyễn Tấn Dũng

- Mã sinh viên: 2A202603031
- Nhóm: 01
- Vai trò: Trưởng nhóm
- Phân công vòng 2: T L1, K1 L4, K2 L5.

## 1. Điểm yếu và mục tiêu cải thiện

Trong vòng 1, bản r1_L1_T.csv có 14 lỗi được K1 phát hiện
trên 101 cuboid, tương đương 1,39 lỗi/10 cuboid.

Trong đó:
- 4 lỗi phát sinh từ tác giả.
- 10 lỗi kế thừa từ pre-label.
- 1 lỗi E1 sai hướng nghiêm trọng.

Mục tiêu vòng 2:
- Giảm xuống không quá 0,70 lỗi/10 cuboid.
- Giảm tỷ lệ lỗi ít nhất 50%.
- Không còn lỗi E1 ngược đầu xe.

## 2. Kết quả thực hiện vòng 2

Đã hoàn thiện ba snapshot cá nhân:

| Lượt | Số cuboid được QC | Số cảnh báo | Quyết định |
| --- | ---: | ---: | --- |
| T L1 | 97 | 19 | Giữ nguyên |
| K1 L4 | 82 | 8 | Giữ nguyên |
| K2 L5 | 68 | 2 | Giữ nguyên |

Tổng cộng 29 cảnh báo:
- E2: 6.
- E3: 2.
- E6: 1.
- E8: 20.

Không thực hiện thay đổi thông số cuboid trong các lượt
xử lý cá nhân. Việc kiểm tra trực quan độc lập chưa được
thực hiện đầy đủ.

## 3. Đánh giá mục tiêu cải thiện

Audit tổng hợp vòng 2 chưa ghi nhận lỗi K1 trên L1.
Tuy nhiên, do giới hạn của quá trình kiểm tra trực quan,
chưa đủ căn cứ xác nhận mức cải thiện thực tế đạt 100%.

Script QC kiểm tra 97 cuboid trên L1, trong khi báo cáo
tổng hợp ghi 98 cuboid. Cần thống nhất phạm vi và phương
pháp đếm trước khi chốt chỉ số cải thiện.

## 4. Đối chiếu kết quả K1 L4 với K2

Script QC tại lượt K1 phát hiện 8 cảnh báo trên 82 cuboid.
Tác giả và reviewer K1 giữ nguyên annotation.

Tại lượt K2, Hùng ghi nhận và sửa 7 lỗi:

| Mã lỗi | Số lượng |
| --- | ---: |
| E2 | 4 |
| E6 | 1 |
| E8 | 2 |
| Tổng | 7 |

Tỷ lệ lỗi bỏ lọt được K2 ghi nhận:
7 / 82 x 10 = 0,85 lỗi/10 cuboid.

Có 7/8 cảnh báo QC khớp với lỗi được K2 ghi nhận,
tương đương 87,5%.

Đây là hạn chế của lượt kiểm K1: chưa xác minh và xử lý
đầy đủ các cảnh báo trước khi bàn giao.

## 5. Bài học kinh nghiệm

- Script QC hỗ trợ phát hiện các trường hợp nghi vấn
  nhưng không thay thế quá trình kiểm tra trực quan.
- Cần đối chiếu camera và point cloud trước khi quyết
  định giữ nguyên hoặc chỉnh sửa cuboid.
- Cần ghi nhận bằng chứng và giải trình từng cảnh báo
  trước khi bàn giao cho reviewer tiếp theo.
- Không sử dụng số dòng audit bằng 0 để khẳng định
  dữ liệu hoàn toàn không có lỗi.

## 6. Kết luận

Đã hoàn thành hồ sơ cá nhân, snapshot và nhật ký QC
vòng 2. Kết quả cải thiện L1 cần được xác nhận bằng
bằng chứng review đầy đủ.

Các lỗi được Hùng phát hiện tại K2 L4 được giữ đúng
người kiểm và lượt kiểm trong audit tổng hợp, không
ghi nhận ngược vào audit cá nhân của Dũng.
