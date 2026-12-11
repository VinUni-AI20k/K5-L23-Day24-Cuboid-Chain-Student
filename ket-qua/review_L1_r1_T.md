# L1 · T1 · Vòng 1 — bản tạm để rà chéo

Task `DAY24-999DOAHONG-L1` (ID 107) nằm trên CVAT local của Phong. K1/K2 cần rà trực tiếp trên máy tác giả theo quy định của lab; branch GitHub chỉ chia sẻ snapshot và ghi chú, không chuyển task CVAT.

## Snapshot và thay đổi

- `snapshots/r0_L1.csv`: 148 cuboid pre-label gốc.
- `snapshots/r1_L1_T.csv`: 142 cuboid, sáu frame `s04f12`–`s04f17`.
- Bản T bỏ sáu hộp trên xe gắn LiDAR, đổi hai ca Car thành Cyclist và căn đáy 29 hộp theo mặt đường ở góc Side.
- Starter QC hiện còn sáu cờ `E6/R_PTS`. Cờ điểm thưa là lời nhắc kiểm tra, không tự xác nhận hộp sai. Chưa đánh dấu bản này là hoàn tất.

| Frame | ID PointPillars | ID CVAT | Lớp | Tâm x, y (m) | Tầm (m) | Điểm trong hộp | Việc cần rà |
| --- | --- | ---: | --- | --- | ---: | ---: | --- |
| `s04f12` | `p20` | 8003 | Car | 21,49; 26,35 | 34,0 | 4 | Xác nhận vật thể/lớp qua camera. |
| `s04f13` | `p12` | 8022 | Car | 1,36; −23,08 | 23,1 | 3 | Rà camera; so với `s04f16 p20` gần vị trí. |
| `s04f13` | `p15` | 8024 | Car | 9,73; −26,91 | 28,6 | 2 | Xác nhận xe; kiểm hộp gần `p26`. |
| `s04f13` | `p26` | 8035 | Car | 12,30; −25,61 | 28,4 | 2 | Xác nhận xe; kiểm hộp gần `p15`. |
| `s04f15` | `p19` | 8078 | Car | −7,66; 22,89 | 24,1 | 3 | Xác nhận vật thật; snapshot trước căn đáy có 0 điểm trong hộp. |
| `s04f16` | `p20` | 8103 | Car | 0,49; −22,46 | 22,5 | 2 | Rà camera; so với `s04f13 p12`. |

Chưa kết luận `occluded` cho các ca này. Reviewer cần kiểm tra vật thật, lớp, phạm vi hộp, che khuất và hộp trùng. Cũng cần rà vật thiếu, nhất là Bus/Truck, theo guideline mà nhóm thống nhất. Ghi lỗi đã xác nhận vào `audit_log_r1.csv`; giữ các ca mơ hồ trong audit với bằng chứng thay vì tự suy đoán.

Theo `scripts/prelabel.py cost`, ước tính hiện tại là 111 giữ, 29 sửa, 8 xóa, 2 thêm; chi phí 18,9 so với 142 vẽ từ đầu (tiết kiệm 86,7% theo công thức script). Đây là số đo của script, không thay cho đánh giá đúng/sai nhãn.
