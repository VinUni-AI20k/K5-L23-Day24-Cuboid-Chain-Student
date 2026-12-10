# Đối chiếu và sửa bản L2 K1 bị ghép hai phiên bản

Kiểm tra ngày 2026-12-10. File cần dùng: `snapshots/r1_L2_K1.csv`.

## Kết luận

Main tại mốc `a7740c42426a81a4cf06a5fba1bc53d66c19f16e` có 101 hộp trong file L2 K1. Dữ liệu đúng bằng hai bảng 46 và 55 hộp ghép lại. Có 46 hàng trùng frame, class, hình học và occluded nhưng khác ID; không phải 46 khóa frame/ID bị lặp. Vì vậy chỉ kiểm trùng ID sẽ không phát hiện lỗi ghép này.

Bản Trại gửi và xác nhận đã kiểm có **46 hộp trên 6 frame**, không có hàng trùng hình học hoặc trùng frame/ID. Bản này bằng L2 T vì Trại xác nhận không phát hiện lỗi ở lượt K1. Không thể kết luận file gốc Trại gửi bị lặp từ việc file main mang tên phần Trại kiểm.

## Dấu vết Git

| Mốc | Nội dung L2 K1 |
| --- | --- |
| 833c0f3 | Bản 55 hộp, bộ ID khác. |
| 27123cb | Quang lưu bản sau Trại kiểm K1: 46 hộp. |
| fc8bf0f | Merge tạo bảng ghép 46 + 55 hộp và một tiêu đề CSV lặp. |
| 7412fd8 | Nhánh trai dùng lại đúng bản 46 hộp. |
| 06e20d6 | Nhánh quang giữ riêng bản 55 hộp, lưu bản task52 46 hộp trong doi-chieu. |
| 52bd672 | Merge lại thành 101 hộp, không còn tiêu đề lặp nhưng hai bộ ID cùng tồn tại. Bản này vào main qua PR #12. |
| a5421f7 | Quang đã sửa lại về đúng bản 46 hộp Trại xác nhận trên nhánh quang. |

Đây là dấu vết phiên bản và merge, không dùng để suy người gây lỗi khi gán nhãn. Chín hộp chỉ có ở bản 55 hộp không được tự tính thành chín E5 hoặc chín hộp ma.

## Bản sửa trên trai

Đồng bộ đúng byte `snapshots/r1_L2_K1.csv` từ commit `a5421f75ffbc3849f155fccda2a39467f2351ce3` của Quang. Không cherry-pick những thay đổi hồ sơ khác. Nội dung đồng thời khớp bản Trại cung cấp và bản lưu `snapshots/doi-chieu/r1_L2_K1_task52.csv`.

SHA256: `2279e4ee8743a7eab6c9f97d5d78aef0016e9348a90a6c990ef24d91b310cf76`.

| Frame | Số hộp |
| --- | ---: |
| s02f05 | 12 |
| s02f15 | 9 |
| s02f25 | 6 |
| s02f35 | 9 |
| s02f45 | 4 |
| s02f55 | 6 |
| **Tổng** | **46** |

Đã kiểm 11 cột, không tiêu đề lặp, không lặp frame/ID, không lặp hình học trong cùng frame, đúng 6 frame theo lịch. Chưa sửa thêm/xóa hộp bằng suy đoán từ camera; đây là phục hồi đúng snapshot bàn giao trước đó. Bản 101 và 55 hộp vẫn còn trong lịch sử Git để đối chiếu.

## Ảnh hưởng tới báo cáo QC

Không thay đổi số đo. Lần đo 7 luật trên audit chính thức đã dùng bản task52 46 hộp có cùng hash, không dùng bản ghép 101 hộp. Kết quả vẫn là 23/56 lỗi khớp và 161 cờ; recall theo audit có cuboid 41,07%, precision tối thiểu 14,29%. Manifest tiếp tục khóa nguồn đã đo tại main a7740c4 để tái lập kết quả.

Nhóm review và merge bản sửa từ trai hoặc sửa tương đương trên quang; chỉ giữ một bản 46 hộp ở đường dẫn K1 chính thức. Không ghép thêm các hàng của bản 55 hộp khi giải quyết merge conflict.
