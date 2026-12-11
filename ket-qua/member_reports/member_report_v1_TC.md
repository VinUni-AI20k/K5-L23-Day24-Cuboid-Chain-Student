# Member report v1 · TC (duchanhdev)

Viết sau vòng 2. Số liệu đo bằng `checks.py` hiện hành trên các snapshot đã nộp, không lấy từ gold. Lệnh: `python ket-qua/checks.py ket-qua/snapshots/<snapshot>.csv --data-vf Data-VF/Data-VF`.

## Chỉ số cá nhân (cam kết ở v0)

**Số cờ E7 còn sót trên snapshot của lượt kiểm tôi phụ trách: mục tiêu giảm từ 19 xuống ≤ 12 ở vòng 2.**

| Lượt kiểm | Snapshot | Hộp | Cờ E7 | Cờ tổng | Theo mã lỗi |
| --- | --- | ---: | ---: | ---: | --- |
| v1 L1 K2 | `r1_L1_K2.csv` | 100 | 9 | 15 | E7 9, E3 4, E2 1, E6 1 |
| v1 L2 K1 | `r1_L2_K1.csv` | 55 | 6 | 11 | E7 6, E2 2, E3 2, E6 1 |
| v2 L1 K1 | `r2_L1_K1.csv` | 99 | 4 | 17 | E3 7, E4 3, E6 3, E7 4 |
| v2 L2 K2 | `r2_L2_K2.csv` | 52 | 4 | 6 | E7 4, E2 2 |
| v2 L5 K2 | `r2_L5_K2.csv` | 91 | 2 | 3 | E7 2, E3 1 |

Tổng E7 trên 3 lượt K vòng 2: **10 cờ** (L1 4, L2 4, L5 2). Mục tiêu ≤ 12 cho cùng nhóm lượt kiểm ở vòng 1 (L1 K2 + L2 K1 = 15 E7) → **đạt**. Cách đo giống v0: đếm cờ có `ma_loi = E7` sau khi tôi kiểm, trên cùng bộ 6 frame mỗi phần.

## Việc đã làm (vòng 2)

| Phần việc | Lượt | Kết quả |
| --- | --- | --- |
| L3 | T | `r2_L3_T.csv` 104 cuboid (task 73, từ `r1_L3_K2`): sửa 15 hộp (10 dời theo cụm, 5 đáy), sau đó chỉnh rộng 3 Bus theo CR-L2-02 (2,90/2,90/2,40 m). Cờ 37 → 30. |
| L2 | K2 | `r2_L2_K2.csv` 52 cuboid (task 76, từ `r2_L2_K1`): giữ 8 hướng và 2 hộp ma đã xoá của K1; sửa 3 hộp theo cụm rồi trả lại vị trí K1 vì xe chỉ thấy một mặt. Cờ 6. |
| L5 | K2 | `r2_L5_K2.csv` 93 cuboid (task 74, từ `r2_L5_K1`): 3 cờ đã xem, 2 là cờ nhầm, 1 E3 thật (Car cao 1,15 m). |
| L1 | K1 | `r2_L1_K1.csv` 100 cuboid (task 77, từ `r2_L1_T`): đo mép cụm cho cả 18 cờ, chỉ hạ đáy hộp 4907 (0,30 m), giữ 17 cờ còn lại. |
| Guideline | — | v0; đề xuất v1 (CR-L2-01/02/03) đã được Lead chốt thành `guideline_v1.md`. |

## Ba kết luận

1. **So mép cụm (p2–p98) thay vì tâm trung bình là thay đổi đã đạt hiệu quả:** ở L1 K1, tâm cụm khiến tôi định dời 9 hộp, nhưng so mép cho thấy chỉ 1 hộp cần hạ đáy; tôi đã hoàn 8 hộp kia. Cùng với L2 K2 (trả 3 hộp về K1), đây là bằng chứng rằng với vật chỉ thấy một mặt, tâm cụm không phải tiêu chí đúng.
2. **Mã cờ bắt đúng điều kiện nhưng không đồng nghĩa với hộp sai:** E7 còn 4 ở L1 K1 và 4 ở L2 K2, trong đó phần lớn là Cyclist có cụm rộng hơn hộp hoặc hộp có thể gộp hai vật. Cần camera mới kết luận được, nên tôi giữ nguyên và ghi lý do.
3. **Cờ E3/E4 ở lớp lớn (Bus, Truck) là phần mở lớn nhất:** L1 K1 còn 7 E3 và 3 E4, L3 T còn 7 E3, chủ yếu là rộng cụm lớn hơn hộp hoặc chiều dài không khớp. Đây là những hộp cần xem ảnh, không sửa bằng số.

## Lỗi lặp lại cả nhóm → đề xuất đổi quy tắc

- Đã duyệt: CR-L2-01/02/03 (kích thước theo lớp, rộng Bus 2,4–2,9 m, ngưỡng che khuất).
- Đề xuất mới cho `script_report` mục 8–9: (a) thêm luật E1 so hướng hộp với trung vị hướng xe cùng làn, vì 8/12 lỗi L2 là hộp ngược đầu 180° mà `R_NGUOC`/`R_TRUC` không bắt; (b) với E6, đối chiếu camera thay vì số điểm trong hộp, vì hộp ma trên bụi cây vẫn có nhiều điểm.

## Lưu ý

Báo cáo là phản hồi nghề nghiệp, không dùng để xếp hạng. Các nhận định về nguyên nhân giảm cờ là suy luận của tôi, không phải số đo. Trong phiên này tôi đã tự sửa nhiều lỗi (dựng K2 sai bản gốc, dời hộp khi chỉ thấy một mặt); các con số trên là bản cuối đã đối chiếu với nguồn.
