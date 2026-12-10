# Báo cáo Quang · Vòng 2

## Đầu vào L2 đã nhận

Đã nhận `r1_L2_K2.csv` do Hương đưa lên nhánh huong, commit nguồn a852595 (các commit thêm file cf95798/703921a). Bản K2 vòng 1 có 55 hộp/6 frame. K1 do Trại xác nhận trước đó có 46 hộp.

Đối chiếu nối được 46 cặp cùng frame, class và hình học, nhưng ID khác. Có 9 hộp chỉ nằm trong K2: 4 Car, 4 Pedestrian, 1 Cyclist. Audit tổng hợp chính thức mới đã ghi đủ 9 ca E5 do Hương kiểm K2, gồm 3 nặng và 6 chính, tất cả ghi đã sửa; frame/ID khớp bảng 9 hộp bổ sung. Bảng nối ID và 9 hộp bổ sung ở snapshots/doi-chieu/.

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
- Đã nhận r2_L5_T.csv thật của Hùng ở commit 547d4d6, 68 hộp/6 frame. Bản r2_L5_K1.csv được chuẩn bị giữ nguyên T theo yêu cầu Quang; khác bản nháp 75 hộp lấy từ vòng 1 trước đó. Đã xem hai cờ trên hộp #3266 bằng camera/LiDAR và giữ hình học chờ phân xử; chưa kết luận không còn lỗi. L1 K1 đã được Quang chuyển lại xác nhận Trại giữ nguyên 98 hộp; đã có bản r2_L1_K2.csv giữ nguyên K1 theo yêu cầu Quang.
- Chỉ số vòng 1: 8 hộp E8 do K2 ghi thêm / 97 hộp K1 L1 trong 50 m = 8,25%. Xác nhận giữ nguyên L2 không thay cho số đo lượt Quang kiểm K1 L5 ở vòng 2, nên chưa tính mức cải thiện cá nhân từ xác nhận này.
- Audit tổng hợp mới đã có 9 dòng E5 L2 K2 của Hương (3 nặng, 6 chính), ghi đã sửa và khớp 9 hộp bổ sung. Nhóm đã thống nhất dùng guideline v1 theo xác nhận Quang chuyển lại; dấu phiên bản ở guideline_confirmation_Quang.md.
- Theo yêu cầu kiểm L5 mới nhận, đã chạy QC trên r2_L5_T.csv: 68 hộp, 2 cờ E2/E3 trên s05f05 #3266. Đã xem camera cam05/cam06 và điểm LiDAR lân cận, giữ hình học chờ phân xử vì chưa xác định mặt đường dưới vật. Có ứng viên E8 chưa xác nhận, không đổi thuộc tính. Chi tiết ở quang_L5_r2_review.md và quang_L5_r2_qc_review.csv.

## Trạng thái hai lượt kiểm của Quang

| Vai | Đầu vào | File đã chuẩn bị | Còn cần |
| --- | --- | --- | --- |
| K1 L5 | r2_L5_T.csv, Hùng xuất tại 547d4d6, 68 hộp | snapshots/r2_L5_K1.csv, giữ nguyên T | Dũng/K2 phân xử 2 cờ E2/E3 ở #3266 và ứng viên che khuất; có lý do giữ cờ trong báo cáo |
| K2 L1 | r2_L1_K1.csv, 98 hộp; Quang chuyển lại xác nhận Trại giữ nguyên | snapshots/r2_L1_K2.csv, giữ nguyên K1 theo yêu cầu Quang | Ghi audit hoặc số đo nếu có phát hiện mới; không tự tính lỗi bằng 0 chỉ từ file giống nhau |

Trạng thái và nguồn file ở quang_round2_readiness.json. Không lấy việc hai CSV giống nhau thành số lỗi bằng 0 hoặc mức cải thiện đã đạt. Nhóm đã thống nhất guideline v1 theo xác nhận Quang chuyển lại; dùng đúng phiên bản và ghi rõ thay đổi tiêu chuẩn khi diễn giải hai vòng.

## Xác nhận bàn giao L1

Quang thông báo Trại đã xác nhận kết quả L1 K1 giữ nguyên. Hai file r2_L1_K1.csv và r2_L1_K2.csv đã chuyển khỏi thư mục nháp vào snapshots/, cùng 98 hộp/6 frame. Nguồn file ban đầu là bản cuối vòng 1; việc dùng lại được ghi nhận theo xác nhận Quang chuyển lại, không thêm thời gian kiểm hay dấu hiệu quan sát chưa được cung cấp.

Đã có đủ file cho ba vai của Quang vòng 2: T L2 (55 hộp), K1 L5 (68 hộp), K2 L1 (98 hộp). Số đo cải thiện vẫn chưa có; đủ file không thay cho QC5 và Gold của cả nhóm.
