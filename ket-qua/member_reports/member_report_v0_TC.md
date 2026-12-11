# Member report v0 · TC (duchanhdev)

Ghi trước vòng 2. Số liệu lấy từ các snapshot đã nộp, không lấy từ gold.

## Chỉ số cá nhân (chốt trước vòng 2)

**Số hộp lệch tâm (E7) còn sót trong hộp của lượt kiểm tôi phụ trách: mục tiêu giảm từ 19 xuống ≤ 12 ở vòng 2, cùng định nghĩa (cờ E7 của `checks.py` trên snapshot sau khi tôi kiểm, mẫu số là số hộp có ≥ 10 điểm trong vành quanh hộp).**

Cách đo: chạy `checks.py` trên snapshot của lượt kiểm, đếm cờ có `ma_loi = E7`, chia cho số hộp có điểm. Vòng 1 tôi đo được 19 cờ E7 khi bắt đầu kiểm L1 K2 (bản K1 của TB có 17 E7 ở L1; cộng thêm 2 E7 ở L2 K1) và còn 12 cờ sau khi sửa.

## Việc đã làm

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L3 | T | `r1_L3_T.csv`: 104 cuboid (giữ 71, sửa 12, xóa 73, thêm 21); `flags_L3_r1_T.csv`: 33 cờ |
| L2 | K1 | `r1_L2_K1.csv`: 55 cuboid (sửa 11 hộp, xóa 1 hộp ma); task 69 |
| L1 | K2 | `r1_L1_K2.csv`: 102 cuboid (dời 11 hộp, hạ 1 hộp); task 70 |
| Guideline | — | v0 có Bảng 4.3; đề xuất v1 áp CR-L2-01/02/03 |

## Thay đổi sẽ thử ở vòng 2

- Đo cụm điểm theo hệ hộp trước khi mở ảnh camera cho mọi cờ E7 (đã dùng ở L1 K2, sẽ làm với K1 L4 và K2 L2), để chỉ mở ảnh khi số đo chưa kết luận.
- Ghi audit ngay trong lúc kiểm, mỗi lỗi một dòng có mã và số đo, thay vì ghi sau.
