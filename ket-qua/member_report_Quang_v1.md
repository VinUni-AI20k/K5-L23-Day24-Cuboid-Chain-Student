# Báo cáo Quang · Vòng 2

## Đầu vào L2 đã nhận

Đã nhận `r1_L2_K2.csv` do Hương đưa lên nhánh huong, commit nguồn a852595 (các commit thêm file cf95798/703921a). Bản K2 vòng 1 có 55 hộp/6 frame. K1 do Trại xác nhận trước đó có 46 hộp.

Đối chiếu nối được 46 cặp cùng frame, class và hình học, nhưng ID khác. Có 9 hộp chỉ nằm trong K2: 4 Car, 4 Pedestrian, 1 Cyclist. Đây là khác biệt giữa hai file; chưa tự gán 9 lỗi E5 hoặc khẳng định ai thêm khi chưa có audit bàn giao tương ứng. Bảng nối ID và 9 hộp bổ sung ở snapshots/doi-chieu/.

## Bản tác giả vòng 2

Theo yêu cầu giữ nguyên nhãn và không kiểm thêm, đã cập nhật `r2_L2_T.csv` từ đúng bản K2 mới nhận, giữ nguyên 55 hộp, ID và thuộc tính. Bản T vòng 2 46 hộp tạo trước đó đã được thay thế bằng nguồn K2 mới; bản cũ giữ trong local và lịch sử Git. Đây là cập nhật dữ liệu xuất phát, không ghi nhận thêm một lượt kiểm bằng mắt đối với 9 hộp bổ sung.

| Frame | Số hộp |
| --- | ---: |
| s02f05 | 13 |
| s02f15 | 11 |
| s02f25 | 9 |
| s02f35 | 9 |
| s02f45 | 6 |
| s02f55 | 7 |
| Tổng | 55 |

## Bàn giao và các lượt còn lại

- Đã tạo `r2_L2_K1.csv` và `r2_L2_K2.csv` bằng cách sao nguyên `r2_L2_T.csv` theo yêu cầu người dùng. Ba file cùng 55 hộp và giống từng byte, không phát sinh chỉnh sửa nhãn.
- Theo xác nhận Quang chuyển lại trong phiên làm việc: Hương đã kiểm K1, Trại đã kiểm K2 và xác nhận giữ nguyên kết quả L2 vòng 2. Hai snapshot tương ứng đều có 55 hộp, không thay đổi so với bản T. Nguồn xác nhận là thông báo của Quang; không bổ sung thời gian, thao tác hoặc phát hiện lỗi ngoài nội dung đã được thông báo.
- Quang là K1 L5 và K2 L1 ở vòng 2; chưa có kết quả thực tế để tự ghi đã xong.
- Chỉ số vòng 1: 8 hộp E8 do K2 ghi thêm / 97 hộp K1 L1 trong 50 m = 8,25%. Xác nhận giữ nguyên L2 không thay cho số đo lượt Quang kiểm K1 L5 ở vòng 2, nên chưa tính mức cải thiện cá nhân từ xác nhận này.
- Cần Hương bàn giao ghi chú cho chênh lệch 9 hộp và nhóm thống nhất mốc áp dụng guideline. Chưa chạy QC mới theo yêu cầu không kiểm thêm của người dùng.

## Hai lượt còn cần bản đầu vào vòng 2

| Vai của Quang | File cần nhóm gửi | File Quang xuất sau lượt kiểm |
| --- | --- | --- |
| K1 L5 | Hùng: r2_L5_T.csv | r2_L5_K1.csv, rồi chuyển Dũng K2 |
| K2 L1 | Trại: r2_L1_K1.csv | r2_L1_K2.csv |

Đã rà các nhánh remote trong lần cập nhật này, chưa có hai bản đầu vào trên. Trạng thái và dấu vết ba file L2 được lưu ở quang_round2_readiness.json. Chưa tạo đầu ra K1 L5/K2 L1, chưa lấy số vòng 1 thay cho số đo vòng 2. Khi có đầu vào, giữ nguyên bản trước kiểm và ghi audit thật cho các thay đổi hoặc xác nhận giữ nguyên nhãn.

Đã chuẩn bị hai bản nháp giữ nguyên dữ liệu cuối vòng 1 trong `du-thao-Quang/`: L5 có 75 hộp và L1 có 98 hộp. Bản nháp có file nguồn ghi rõ, chưa thay đầu ra vòng 2 chính thức hoặc kết quả kiểm của Quang.
