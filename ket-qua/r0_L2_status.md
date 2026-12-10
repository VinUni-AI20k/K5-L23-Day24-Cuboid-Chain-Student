# Trạng thái tìm snapshot r0 L2

Chưa tìm được bản `r0_L2.csv` được lưu trước khi gán nhãn.

Đã tra các nhánh remote của repo nhóm, lịch sử Git có đường dẫn r0_L2.csv, các file trên checkout hiện tại và vùng Downloads liên quan. Không thấy bản r0 L2 hoặc file pre-label L2 ban đầu trong các nguồn này. ZIP backup task được tạo sau K1 không phải bản trước khi gán.

Trong quy trình tạo task 52 của phiên làm việc này, gói đưa vào CVAT chỉ có 6 point cloud và ảnh camera, không có annotation; Quang chọn gán thủ công. Bản tác giả đã lưu là `r1_L2_T.csv` với 46 hộp. Đây là thông tin về nguồn dữ liệu, không thay thế snapshot r0 có dấu vết thời điểm ban đầu.

Không xuất annotation hiện tại rồi đổi tên thành r0; không dùng T/K1/K2 hoặc bản pre-label của task khác thay vào. Cũng chưa tự tạo một CSV chỉ có tiêu đề để giả làm snapshot đã lưu lúc đầu.

Đề nghị Dũng/Coach xác nhận cách xử lý thiếu bản gốc đối với phần L2 gán thủ công. Nếu còn bản export hoặc backup trước khi vẽ ở nơi khác, cần cung cấp đúng file cùng task/6 frame để kiểm nguồn trước khi bổ sung. Mục r0 L2 hiện vẫn thiếu, chưa ghi là đã hoàn tất.
