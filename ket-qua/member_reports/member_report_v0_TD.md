# Member report v0 · TD (thinhnguyen83205)

Ghi trước vòng 2. Số liệu lấy từ snapshot và audit đã nộp, không lấy từ gold.

## Điểm yếu vòng 1 (từ audit K1 của TE trên L4)

TE ghi 33 dòng lỗi trên `r1_L4_T.csv` (119 cuboid). **E6 (hộp ma) chiếm 31/33 dòng (94%)**. Các dòng còn lại là E2 1 dòng và E3 1 dòng, cùng nằm ở hộp 30874.

Nguồn của 31 hộp ma:
- 27 hộp là hộp tôi tự thêm mới. Tôi thêm 37 hộp không có trong `r0_L4.csv`, vậy 27/37 = 73% hộp thêm mới là hộp ma.
- 4 hộp là pre-label tôi giữ lại mà không xóa.

Theo ghi chú của TE, camera không thấy vật, còn cụm điểm LiDAR là cây và hàng rào. 28/31 hộp ma nằm trong 30 m. Chúng tập trung ở s03f55 (9 hộp), s01f48 (8), s02f35 (8) và s03f13 (6).

| Mã | Số dòng | Ghi chú |
| --- | ---: | --- |
| E6 hộp ma | 31 | 27 hộp thêm mới, 4 hộp pre-label giữ lại |
| E2 đáy | 1 | 30874, đáy lệch 0,52 m |
| E3 kích thước | 1 | 30874, chiều cao 1,30 → 1,59 m |

`checks.py` chạy trên cùng snapshot gắn 46 cờ cho 119 cuboid. Luật R_LECH (E7) gắn 40 cờ và trùng 25/31 hộp ma, vì hộp đặt trên cây hoặc hàng rào thì tâm hộp lệch khỏi cụm điểm. R_PTS (E6) chỉ gắn 1 cờ. Như vậy luật E6 hiện tại không bắt được loại hộp ma này, còn R_LECH là dấu hiệu tốt hơn.

## Chỉ số cá nhân (chốt trước vòng 2)

**Số dòng E6 mà K1 ghi trên snapshot tác giả của tôi (`r<n>_L4_T.csv`), tính trên 10 cuboid: vòng 1 = 31/119 = 2,61; mục tiêu vòng 2 ≤ 0,80.**

Cách đo: đếm các dòng `audit_log_r<n>.csv` có `lat = L4`, `luot = 2`, `ma_loi = E6`, chia cho số cuboid của `r<n>_L4_T.csv`, nhân 10. Hai vòng dùng cùng phần việc L4, cùng 6 frame và cùng định nghĩa E6 ở mục 8.1.

Tôi ghi thêm hai số phụ để giải thích kết quả:
- tỷ lệ hộp tôi thêm mới bị ghi E6: vòng 1 là 27/37;
- số cờ R_LECH trên `r<n>_L4_T.csv`: vòng 1 là 40/119.

Khác biệt cần ghi rõ khi so hai vòng:
- vòng 2 bắt đầu từ `r1_L4_K2.csv`, mà bản này đã xóa phần lớn hộp ma;
- người kiểm K1 ở vòng 2 là TA, không phải TE.

Vì vậy số vòng 2 thấp hơn chưa chắc là nhờ hành động của tôi. Tôi sẽ báo riêng số hộp tôi thêm mới ở vòng 2 và số hộp trong đó bị ghi E6.

## Việc đã làm

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L4 | T | `r0_L4.csv` 182 pre-label → `r1_L4_T.csv` 119 cuboid: giữ 57, sửa 48, xóa 77, thêm 14 theo `prelabel.py cost`. Chi phí sửa 61,1 so với 119 nếu vẽ từ đầu, tiết kiệm 48,7%. Task 9. |
| L2 | K2 | Đang kiểm: `r1_L2_K1.csv` (55 cuboid) đã nạp vào task 12 trên máy TD. Số dòng audit và `r1_L2_K2.csv` sẽ bổ sung sau. |
| L3 | K1 | Đang kiểm: `r1_L3_T.csv` (104 cuboid) đã nạp vào task 11 trên máy TD, ID nối về bản gốc. Số dòng audit và `r1_L3_K1.csv` sẽ bổ sung sau. |
| QC5 | — | Công cụ lấy mẫu có hạn ngạch (≥ 60 cuboid, ≥ 10 mỗi phần việc, frame bẫy, dải 30–50 m, có seed), chốt danh sách quét E5 và cộng tổng cho `qc5.html`. Đã chạy thử trên bộ 30 frame. |

## Thay đổi sẽ thử ở vòng 2

- Chỉ thêm hộp khi thấy vật trên ảnh camera, hoặc khi cụm điểm có hình dạng xe hay người ở cả view Top lẫn view Side. Không thêm hộp cho cụm điểm sát cây hoặc hàng rào.
- Trước khi lưu, chạy `checks.py` và mở lại từng hộp bị R_LECH gắn cờ. Hộp không có vật thì xóa, hộp có vật thì chỉnh tâm.
