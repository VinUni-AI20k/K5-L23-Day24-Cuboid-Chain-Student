# Làm lại vòng T · Nhóm T12

Mục tiêu: mỗi tác giả kiểm tra lại **6 frame phần mình**, xóa cuboid rác hoặc trùng, thêm cuboid bị thiếu, rồi xuất snapshot T mới để K1/K2 kiểm tiếp. Kiểm tra thêm lớp và vị trí hộp khi cần để nhận diện vật. Dùng cuboid **Shape**, đối chiếu ảnh camera và các góc LiDAR; ca không chắc ghi lại để phân xử.

## Phân công

| Phần | Tác giả sửa vòng T | Frame | K1 → K2 |
|---|---|---|---|
| L1 | quangts2531 | `s03f54 s05f01 s01f08 s02f55 s04f16 s04f58` | rifujin123 → Derr |
| L2 | rifujin123 | `s03f44 s02f35 s01f12 s04f43 s05f37 s05f41` | viewer1102 → Derr |
| L3 | Derr | `s02f00 s04f50 s03f27 s02f52 s01f15 s01f51` | viewer1102 → PDManh23 |
| L4 | viewer1102 | `s05f29 s04f36 s03f08 s02f25 s02f37 s05f07` | PDManh23 → quangts2531 |
| L5 | PDManh23 | `s02f36 s01f28 s03f14 s01f25 s04f06 s05f22` | quangts2531 → rifujin123 |

Danh sách này lấy từ [`ket-qua/schedule.csv`](ket-qua/schedule.csv). Mỗi người tạo task trên CVAT local của **mình**; K1 và K2 sau đó kiểm tại máy tác giả theo thứ tự trong bảng.

## Chuẩn bị trên máy mỗi người

1. Pull bản mới nhất của fork nhóm; mở terminal PowerShell tại thư mục gốc repo Day 24. Cần Python 3.11+, CVAT local **2.83 trở lên trong nhánh 2.x**, và CVAT SDK cùng nhánh phiên bản với server. Đọc `http://localhost:8080/api/server/about`; ví dụ với CVAT 2.83.x:

   ```powershell
   python -m pip install -r requirements.txt "cvat-sdk==2.83.*"
   ```

2. Giải nén `Data-VF` của Coach trên máy. Chuẩn bị [repo Day 14](https://github.com/VinUni-AI20k/K5-L23-Day14-PointPillars-Prelabel), dùng công cụ của repo đó để chuyển BIN sang PCD và đóng gói ảnh camera. Không cần chạy lại PointPillars hay cài PyTorch cho quy trình này.

   ```powershell
   git clone https://github.com/VinUni-AI20k/K5-L23-Day14-PointPillars-Prelabel.git local/day14
   ```

   Nếu đã có repo Day 14, bỏ qua clone và dùng đường dẫn thực tế. Chạy kiểm tra, thay đường dẫn và tài khoản bằng thông tin máy mình:

   ```powershell
   python -X utf8 check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_CVAT --data-vf "DUONG_DAN_DATA_VF"
   ```

## Tạo task và nạp nhãn đang có

Thay `L2` bằng phần mình, `TEN_CVAT` bằng tài khoản CVAT local, `Data-VF` và `local/day14` bằng đường dẫn thực tế. Chương trình sẽ hỏi mật khẩu; không ghi mật khẩu vào repo hoặc lệnh chia sẻ.

```powershell
python -X utf8 scripts/lam_lai_vong_t.py tao --part L2 --user TEN_CVAT --data "Data-VF" --day14 "local/day14"
```

Script lấy đúng 6 frame từ lịch, tạo task mới và nạp **bản cuối hiện có** `ket-qua/snapshots/r2_L2_K2.csv` làm điểm bắt đầu. Nó giữ lớp, hình học và `occluded`, nhưng CVAT cấp **ID mới**: không dùng ID cũ trong audit để nhận diện hộp mới. Không cần chạy PointPillars. Nếu muốn chọn snapshot khác, thêm `--source "DUONG_DAN_SNAPSHOT.csv"` và thống nhất với nhóm trước.

Sau khi chạy, mở URL task được in ra, kiểm đủ 6 frame, ảnh camera và nhãn đã nạp. Ghi ID task lại. Script từ chối tạo task trùng tên; nếu có lỗi sau khi task đã được tạo, kiểm task theo ID in ra trên CVAT trước khi xử lý, tránh tạo trùng hoặc nạp hai lần. **Task 57 của rifujin123 dùng bộ frame cũ, không dùng cho L2 của lịch này.**

## Checklist vòng T cho mỗi người

- [ ] Mở từng frame; kiểm đủ vật trong phạm vi bài yêu cầu, kể cả vật bị che hoặc thưa điểm.
- [ ] Xóa cuboid không tương ứng vật thật, cuboid trùng hoặc nhầm sang nền/cây; đối chiếu camera trước khi xóa ca không rõ.
- [ ] Thêm cuboid Shape cho vật thực sự còn thiếu; chọn đúng lớp `Car`, `Truck`, `Bus`, `Cyclist` hoặc `Pedestrian` theo guideline nhóm.
- [ ] Khi thêm/sửa, căn hộp theo vật, kiểm đáy, tâm, kích thước, hướng đầu và che khuất; ghi lại ca chưa đủ bằng chứng.
- [ ] Nhấn lưu trong CVAT. Kiểm lại 6 frame và lưu ID task trước khi xuất.
- [ ] Xuất snapshot T mới theo lệnh bên dưới, báo K1 tới kiểm trên máy mình, ghi audit trong từng lượt.

## Xuất snapshot T đúng vị trí nộp

Thay `L2`, tài khoản và `123` bằng phần việc, tài khoản và ID task của mình:

```powershell
python -X utf8 scripts/lam_lai_vong_t.py xuat --part L2 --user TEN_CVAT --task 123 --replace
```

Script kiểm đúng 6 frame, xuất theo định dạng chuẩn `frame,id,class,x,y,z,l,w,h,yaw,occluded` vào **`ket-qua/snapshots/r1_L2_T.csv`**. Đổi `L2` sẽ tự đổi tên file tương ứng. Vì repo đã có file T cũ, `--replace` là cần thiết: script sao lưu file cũ vào `local/snapshot-backups/` trước khi thay. Không commit thư mục `local/`. Không xóa hoặc ghi đè `r0`.

## Sau khi xuất T

1. K1 kiểm trên máy tác giả, lưu và xuất `r1_L<n>_K1.csv`; K2 làm tiếp và xuất `r1_L<n>_K2.csv`, theo [hướng dẫn gốc](ngay-24/lab-24.md#nạp-pre-label-và-xuất-snapshot). Các file K1/K2 cũ đang tồn tại: lưu dự phòng trước khi thay; `export_snapshot.py` không tự ghi đè. Ghi audit mới tương ứng đúng ID của snapshot trước mỗi lượt.
2. Vì bộ T và ID đã thay đổi, các snapshot K1/K2 cũ, audit, kết quả script, báo cáo cải thiện, bộ v1, QC 5, quyết định, Gold và slide cũ **không tự còn hiệu lực**. Nhóm cần thực hiện lại các chặng liên quan, giữ bằng chứng và cập nhật số liệu thực tế; không giữ quyết định Release cũ khi chưa nghiệm thu lại.
3. Đầu mối gom lại hồ sơ, chạy `python -m labkit --checkpoint round-1` rồi các checkpoint tiếp theo. Công cụ chỉ kiểm hình thức. Không commit dữ liệu VF, ảnh camera, ảnh BEV, Gold hoặc mật khẩu lên fork.
