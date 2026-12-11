# Xác minh cờ chưa khớp audit vòng 1

Ngày đối chiếu: 2026-12-10. Phụ trách hồ sơ: Trại. Người thực hiện lượt đối chiếu bằng công cụ: Codex. **Chờ nhóm review/ký duyệt**, không ghi thành Trại hoặc nhóm đã kiểm bằng mắt và duyệt các kết luận mới.

## Phạm vi và kết quả

Đã rà BEV và mặt cắt bên của **138 cờ chưa khớp audit**, gom thành **83 ca frame/hình học/mã lỗi**, và đối chiếu camera đồng bộ khi có góc quan sát phù hợp. Những hộp quanh gốc cảm biến không có góc camera phù hợp được giữ chưa đủ cơ sở. Hai bản T/K1 được gom chỉ khi cùng frame, class, x/y/z, l/w/h, yaw và occluded; giữ đủ từng khóa snapshot/ID trong bảng cờ. Đây là lượt phân loại bằng dữ liệu lớp, không dùng Gold.

| Kết luận đối chiếu | Số cờ | Số ca cảnh/mã lỗi | Cách sử dụng |
| --- | ---: | ---: | --- |
| `co_nham` | 4 | 2 | Kết luận FP E3 của lượt kiểm bằng công cụ, gửi nhóm xác nhận. |
| `co_co_so_giu` | 87 | 57 | Có bằng chứng hỗ trợ giữ cờ để người kiểm rà; chưa thêm thành TP của audit chính thức. |
| `chua_du_co_so` | 47 | 24 | Đã xem nhưng còn mơ hồ về vật thể/độ sâu/đáy/che khuất; không ép kết luận FP hoặc TP. |
| **Tổng** | **138** | **83** | Mỗi cờ chỉ ở một nhóm. |

Chi tiết từng cờ: `qc_unmatched_review_r1.csv`. Quan sát và nguồn chứng cứ từng ca: `fp_evidence_r1.json`. Bảng tổng: `fp_review_summary_r1.json`. Danh sách riêng 4 FP: `fp_verified_r1.csv`.

## Hai ca FP thật được đưa ra review

### FP-L1-4673: cụm nền nhà chờ làm người bị đo quá rộng

- Khóa: `r1_L1_T.csv / s01f15 #4673 / E3` và `r1_L1_K1.csv / s01f15 #4673 / E3`.
- Hộp Pedestrian: L/W/H = **0,784 / 0,7651 / 1,6604 m**.
- R_SIZE lấy cụm **128 điểm**, 48 điểm ở ngoài hình chữ nhật ngang của hộp; dải 2–98% theo hai trục là **1,5019 / 1,0713 m**.
- Camera cam09 và cam08 tại timestamp **1616442596800**, cùng thời điểm LiDAR, thấy người đứng trước nhà chờ. Ảnh chiếu từng điểm cho thấy cụm dùng đo tràn lên cấu trúc nhà chờ/panel/cột quanh người, không phải thân người rộng 1,50 m.
- Kết luận lượt kiểm: cờ E3 nhầm do cụm điểm lẫn nền. Không nới hộp người theo toàn bộ cụm này. Kết luận chỉ nói về E3, không khẳng định mọi thuộc tính khác của hộp đều hoàn hảo.

### FP-L3-5056: cụm nền cạnh người mang túi bị tính vào kích thước

- Khóa: `r1_L3_T.csv / s03f35 #5363 / E3` và `r1_L3_K1.csv / s03f35 #5056 / E3`.
- Hộp Pedestrian: L/W/H = **0,8102 / 0,8446 / 1,4324 m**.
- R_SIZE lấy cụm **185 điểm**, 54 điểm ở ngoài hình chữ nhật ngang của hộp; dải 2–98% là **0,9828 / 1,3623 m**.
- Camera cam08 và cam09 tại timestamp **1616618358500**, đồng bộ với LiDAR. Cam08 thấy người mang túi; phần cụm điểm nới ngang sang mép bồn/nền cạnh người không phải chiều rộng thân người. Ảnh chiếu cụm cho thấy rõ phần điểm ngoài hộp nằm trên nền phía bên trái người.
- Kết luận lượt kiểm: cờ E3 nhầm do cụm lẫn nền. **E8 của cùng người vẫn có cơ sở giữ** vì xe gần che một phần theo hướng nhìn LiDAR. Không gán một kết luận chung cho mọi mã lỗi của cùng hộp.

Đã chạy lại R_SIZE trên cả bốn khóa: kết quả E3 vẫn xuất hiện, số điểm và dải cụm giống nhau giữa T/K1. Vì cùng vật xuất hiện ở hai snapshot nên đây là **4 cờ FP trên 2 vật/cảnh**, không phải bốn vật khác nhau.

## Các ca không được ép thành FP

- 87 cờ có cơ sở giữ gồm nhiều xe/người thật bị xe gần, lan can hoặc dải cây che. Một số cờ trên T tương ứng hình học với lỗi K2 đã ghi trên K1 nhưng audit chính thức chỉ ghi đúng lượt K2; việc không khớp khóa audit không biến cờ T thành FP.
- Hộp không điểm hoặc ít điểm phía sau xe gần: ảnh có xe trong vùng chiếu chưa đủ chứng minh vật ở đúng độ sâu hộp tồn tại. Không kết luận FP E6 chỉ vì nhìn thấy xe gần trong ảnh.
- Hộp rất gần gốc cảm biến không có camera phù hợp, hoặc mặt phẳng đường lẫn dải cây/đường khác cao độ: giữ cần xác minh, không lấy số đo của một mặt phẳng làm chân lý.
- E8 trên hộp mà audit đã ghi E6 hộp ma: giữ cần nhóm chốt cách tính đa lỗi. Không tự biến trường hợp này thành FP chắc chắn để tăng số FP.

## Tái hiện và xem chứng cứ

Các ảnh gốc, BIN và ảnh dựng giữ dưới thư mục `local/`, không đẩy lên Git. Metadata công khai chỉ gồm frame, ID, đường dẫn tương đối trong DATA_VF, timestamp, hash và quan sát. `fp_evidence_r1.json` ghi hash ảnh, LiDAR, calibration và ảnh dựng đã xem. Nhóm có dữ liệu lớp có thể mở đúng nguồn theo các đường dẫn đó.

Tái hiện hai ví dụ E3 và phép chiếu từng điểm:

```powershell
py -3.13 -X utf8 ket-qua/review_fp_examples.py --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --out local/fp_examples
```

Script này chỉ đọc snapshot, chạy lại R_SIZE và tạo ảnh/JSON chẩn đoán. Nó không tự quyết định FP, không đọc audit để điều chỉnh luật, không sửa nhãn và không đưa ảnh lên mạng. Đã chạy bằng dữ liệu thật và đối chiếu lại số điểm/dải cụm/hash ảnh cho cả hai ví dụ.

## Ảnh hưởng tới precision và recall

Giữ nguyên kết quả trên audit Hùng đã merge: **23 TP theo audit, 33 FN theo audit có cuboid, 161 cờ; precision tối thiểu 23/161 = 14,29%, recall 23/56 = 41,07%**. Audit hiện có 67 dòng; 10 E5 chưa có cuboid đầu vào và một E3 ngoài 50 m được báo riêng. Tỷ lệ bao phủ nếu tính cả E5 là 23/66 = 34,85%.

FP tổng thể vẫn **chưa biết**, không ghi bằng 4 hoặc bằng 138. `FP_verified_min=4` chỉ là số kết luận FP của lượt đối chiếu này, chờ nhóm ký duyệt; 47 cờ còn chưa chốt. Không cộng 87 cờ có cơ sở giữ thành TP mới và không tính precision bằng 87/(87+4): đó không phải tập đối chiếu đầy đủ đã được nhóm duyệt. Sau khi nhóm xác nhận/bổ sung audit mới, chạy lại và ghi rõ phiên bản audit.

## Kiến nghị bàn giao

Giữ nguyên 7 luật và profile conservative cho mốc so sánh hai vòng. Ghi thêm hạn chế R_SIZE: cụm liên thông hình học không tương đương mặt nạ vật thể, có thể lấy điểm nhà chờ/bồn cây/nền lân cận. Chạy QC trước chuyền rồi kiểm các cờ bằng camera/LiDAR; không nới hộp hoặc xóa nhãn tự động.

Nhóm review hai ca FP, các ca còn mơ hồ và bộ script trên nhánh trai. Việc merge bộ hỗ trợ QC không đồng nghĩa tất cả cờ đã được chốt hoặc nhãn vòng 2 đã hoàn thành.

Kiểm tra trước bàn giao: 27/27 kiểm thử có sẵn đạt; hai ví dụ chẩn đoán chạy lại trên dữ liệu thật, số điểm/dải cụm/hash camera khớp; toàn bộ 138 khóa cờ gốc giữ nguyên. Code 7 luật, audit chính thức, flags đánh giá và số đo gốc không thay đổi.
