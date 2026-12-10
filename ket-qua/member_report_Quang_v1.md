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
- Lịch quy định Hương K1, Trại K2. Hai file vừa tạo là bản sao giữ nguyên kết quả, không phải bằng chứng về lượt kiểm mới của Hương/Trại; chưa có audit vòng 2 tương ứng để tính kết quả kiểm hoặc mức cải thiện.
- Quang là K1 L5 và K2 L1 ở vòng 2; chưa có kết quả thực tế để tự ghi đã xong.
- Chỉ số vòng 1: 8 hộp E8 do K2 ghi thêm / 97 hộp K1 L1 trong 50 m = 8,25%. Chưa có số đo vòng 2 cùng định nghĩa để tính mức cải thiện.
- Cần Hương bàn giao ghi chú cho chênh lệch 9 hộp và nhóm thống nhất mốc áp dụng guideline. Chưa chạy QC mới theo yêu cầu không kiểm thêm của người dùng.
