# Checklist TC · trước khi nộp mỗi lượt kiểm

Áp dụng cho mọi lượt kiểm (K1/K2) và mọi lần làm tác giả. Mỗi mục có cách kiểm cụ thể, không chỉ lời dặn.

## 1. Trạng thái git/PR
- Không trả lời từ trí nhớ. Chạy `git fetch --prune`, `git log --oneline -5 origin/main` và `gh pr list --state all` trước khi nói bất cứ điều gì về trạng thái.

## 2. Vai trò trong vòng
- Đọc `ket-qua/schedule.csv` (vòng 1) hoặc `ket-qua/schedule_r2.csv` (vòng 2) từ file, không đoán.
- Xác định `r<n>_L<x>_<vai trò>` mình đang làm.

## 3. Bản gốc để kiểm
- K2 luôn dựng từ `r<n>_L<x>_K1.csv`; K1 dựng từ `r<n>_L<x>_T.csv`.
- Sau khi nạp vào CVAT, kiểm ngay: số hộp bằng bản gốc.
- Trước khi nộp: kiểm mọi hộp mà người kiểm trước đã đổi yaw hoặc đã xoá vẫn giữ nguyên.

```powershell
$k1 = Import-Csv ket-qua\snapshots\r2_L2_K1.csv; $k2 = Import-Csv ket-qua\snapshots\r2_L2_K2.csv
"K1=$($k1.Count) K2=$($k2.Count)"
```

## 4. Sửa shape trên CVAT
- Đọc `scripts/export_snapshot.py` trước khi sửa; thứ tự điểm là `x,y,z,rx,ry,yaw,l,w,h` + 7 số 0.
- Chỉ dời hộp khi **đo được** hộp sai (tâm lệch > 0,3 m **và** cụm không trùng mặt hộp nào).
- Không dời hộp khi vật chỉ thấy một mặt: so `u.min/u.max` với `±l/2`, `v.min/v.max` với `±w/2`. Trùng mặt hộp trong ±0,2 m thì giữ nguyên hộp.
- Đáy: chỉ hạ/nâng khi `|z - h/2 - mặt_đường| > 0,3 m` và mặt đường ổn định (độ lệch chuẩn z < 0,15 m).
- Ca không kết luận được bằng số: ghi audit "cần xem ảnh", không tự sửa.

## 5. Sau khi sửa
- Xuất lại snapshot và chạy `checks.py`.
- So diff với bản trước: chỉ những hộp định sửa mới thay đổi.

```powershell
python ket-qua\checks.py <snapshot_moi.csv> --data-vf Data-VF\Data-VF --out local\flags_<...>.csv
```

## 6. Audit
- Mỗi hộp một dòng, đủ 13 cột, ghi chú có dấu phẩy thì đặt trong ngoặc kép.
- Ghi mã lỗi và số đo (m), không chỉ chữ "đã sửa".

## 7. Nộp
- Một PR cho một việc, tên nhánh `tc/r<n>-L<x>-<vai trò>`.
- Body PR ghi: bản gốc, số hộp, số cờ trước/sau, task CVAT, những hộp đã sửa kèm số đo.
- Đẩy PR **trước** khi nhánh được gộp, và kiểm `merge-base --is-ancestor` để chắc commit đã vào main.

## 8. Khi bị báo sai
- Kiểm chéo qua bảng ID (`local/map_ids.py`) trước khi kết luận dữ liệu mất. ID CVAT khác ID gốc của snapshot.
- Nếu người khác đúng: sửa, nêu rõ đã sửa gì, không giải thích tràn lan.
