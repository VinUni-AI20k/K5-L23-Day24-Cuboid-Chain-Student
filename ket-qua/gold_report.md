# Đối chiếu Gold · 999DoaHong

Coach chưa cung cấp kết quả Gold cho bộ v1 đang khóa. Báo cáo dành sẵn các trường chính thức dưới đây. Dùng đúng bốn snapshot K2 vòng 2 đã khóa trong [mã băm bộ v1](replay_summary.json).

| Chỉ số chính thức | Kết quả |
| --- | --- |
| F1 Car, Truck, Bus, Cyclist, Pedestrian | `null` cho từng lớp |
| F1 có trọng số theo số hộp Gold | `null` |
| Số cặp ghép đúng lớp với BEV-IoU ≥0,50 | `null` |
| Ca ngược đầu >90°, sai đáy trung bình và sai tương đối kích thước trung bình | `null` |
| Bắt thật, gây thêm, bỏ lọt ở T → K1 và K1 → K2 | `null` |

## Đối chiếu tham chiếu nội bộ

Phép đo mô phỏng lấy bản tác giả vòng 1 làm mốc và ghép theo frame, lớp, BEV-IoU ≥0,50. Khoảng cách xét là ≤50 m. Số liệu thể hiện mức thay đổi giữa hai bộ nhãn. Do chỉ dịch z, phép dựng giữ nguyên footprint, yaw, lớp và kích thước.

| Lớp | Hộp mốc r1 T | Hộp v1 | Ghép đạt | FP | FN | F1 so với mốc |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | 356 | 356 | 356 | 0 | 0 | 1,000 |
| Truck | 0 | 0 | 0 | 0 | 0 | `null` |
| Bus | 4 | 4 | 4 | 0 | 0 | 1,000 |
| Cyclist | 156 | 156 | 156 | 0 | 0 | 1,000 |
| Pedestrian | 17 | 17 | 17 | 0 | 0 | 1,000 |

Trên 533 cặp, F1 theo trọng số mốc là 1,000, chênh đáy trung bình 0,0041 m, chênh kích thước 0% và 0 ca đổi hướng quá 90°. Cùng một nhãn sai từ bản T có thể tiếp tục ghép đạt ở bản v1, nên các giá trị này chỉ dùng để đối chiếu phiên bản.

## Ca để đối chiếu khi Coach mở Gold

L3 s01f47 #229 là ứng viên bỏ lọt: đáy đo được cao hơn nền ước lượng 0,428 m và cả hai lượt K vòng 2 giữ nguyên tọa độ. Kiểm lại bằng camera và Side, rồi lấy sai số theo Gold để phân loại. L3 s01f47 #248 là ứng viên bắt thật: K1 vòng 2 căn đáy lệch −0,350 m với 63 ô nền và giữ 515/515 điểm thân. Các chuyển tiếp chính thức chờ Gold.
