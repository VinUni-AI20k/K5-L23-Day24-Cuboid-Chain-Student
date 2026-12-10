# Bộ kiểm chéo khi không cùng máy (K1, K2)

Không ai chuyển task CVAT sang máy khác. Người kiểm tự dựng lại task trên CVAT local của mình, rồi nạp nhãn của người trước từ snapshot CSV trong repo. Không gửi BIN, PCD hay ảnh camera: ai cũng có sẵn Data-VF của coach, và các file đó không được commit.

## Cần có
- `git pull` từ fork để có `ket-qua/snapshots/` và `ket-qua/frames/`.
- Data-VF giải nén trên máy bạn, repo Day 14 (để tạo task) và `cvat-sdk` cùng nhánh server. Địa chỉ CVAT luôn là `http://localhost:8080`, đặt `$env:PYTHONUTF8=1`.

## Quy trình cho một phần Ln
Thay `Ln` bằng phần bạn kiểm, `<NGUON>` bằng `T` (nếu bạn là K1) hoặc `K1` (nếu bạn là K2). Lịch ở `TEAM.md`.

1. **Tạo task rỗng đúng 6 frame.** Chép `ket-qua/frames/frames_Ln.txt` vào gốc repo Day 14, rồi chạy từ đó:
   ```powershell
   python scripts/vf_cvat.py prelabel --student SHRIMP-Ln-<tên bạn> --task A --data "<đường dẫn Data-VF>" --frames frames_Ln.txt --host http://localhost:8080 --user <tên đăng nhập CVAT>
   ```
   Lấy ID task từ URL in ra, mở job, kiểm đủ 6 frame và có ảnh camera.
2. **Nạp nhãn của người trước** (từ gốc repo Day 24, task phải còn trống):
   ```powershell
   python scripts/prelabel.py push ket-qua/snapshots/r1_Ln_<NGUON>.csv --host http://localhost:8080 --user <tên đăng nhập> --task <ID>
   ```
   Lệnh chỉ nạp vị trí, kích thước, hướng và lớp. Cờ `occluded` không được nạp: xem cột `occluded` trong CSV rồi bật lại tay cho hộp nào bằng 1.
3. **Kiểm theo guideline** (`ket-qua/guideline_v0.md`). Chạy `python ket-qua/checks.py ket-qua/snapshots/r1_Ln_<NGUON>.csv --data-vf "<Data-VF>"` để lấy danh sách cờ gợi ý.
4. **Ghi audit ngay khi tìm ra lỗi**, mỗi lỗi một dòng trong `ket-qua/audit_log_r1.csv` (cột: `round,lat,frame,box_id,class,tac_gia,nguoi_kiem,luot,ma_loi,muc,da_sua,nguon_loi,ghi_chu`). `box_id` là **id trong file `r1_Ln_<NGUON>.csv`**, không phải id hộp trong task mới của bạn. Tra id bằng cách tìm dòng cùng `frame`, `class` và toạ độ `x,y` gần hộp bạn đang xem. `luot` = 2 cho K1, 3 cho K2.
5. **Sửa rồi xuất snapshot** (tên mới, công cụ không ghi đè file đã có):
   ```powershell
   python scripts/export_snapshot.py --host http://localhost:8080 --user <tên đăng nhập> --task <ID> --out ket-qua/snapshots/r1_Ln_K1.csv
   ```
   (K2 xuất `r1_Ln_K2.csv`.) Nếu báo cuboid không thẳng đứng, đặt lại `rx`, `ry` về 0 cho hộp lỗi.
6. Mở PR gồm snapshot và dòng audit vào `main`, rồi báo Lead.

## Phần nào cần kiểm lúc này
| Phần | Nguồn | Snapshot để nạp | Người kiểm |
| --- | --- | --- | --- |
| L1 | `r1_L1_T.csv` | có | K1: TB, K2: TC (sau K1) |
| L2 | `r1_L2_T.csv` | có | K1: TC, K2: TD (sau K1) |
| L3, L4, L5 | chưa có `r1_T` | chờ tác giả | theo `TEAM.md` |
