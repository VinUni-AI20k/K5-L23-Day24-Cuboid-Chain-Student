# Trại còn cần làm gì · Đối chiếu GitHub mới nhất

Mốc kiểm: main [d0d60c0](https://github.com/dt2576/K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student/commit/d0d60c0500c539dd8bc8fd86e558ae636f6f87dd), ngày 11/12/2026. Phân công theo `TEAM.md`, `schedule.csv`, `schedule_r2.csv`. Cập nhật này chỉ sửa hồ sơ QC, không tạo nhãn/audit/QC5/Gold thay người kiểm.

## Trạng thái phần Trại

| Việc | Đã có | Còn cần |
| --- | --- | --- |
| T L3 vòng 1, K1 Quang L2, K2 Dũng L1 | Snapshot, ghi chú L2 không phát hiện lỗi và audit cá nhân 8 E8 | Các ca K2 L2 bổ sung E5 đã có trong audit 67 dòng; không sửa lại lịch sử lượt K1 không phát hiện lỗi |
| T L3 vòng 2 | CVAT task53, T 59 hộp, ID map, bảng sửa; QC v1 1 E3 giữ có lý do | Hùng/Hương hoàn tất các mục chưa kiểm được ghi trong hồ sơ K2 L3 |
| K1 Dũng/L1 vòng 2 | Snapshot 98 hộp trên main, xác nhận giữ nguyên do Quang chuyển lại | Cục bộ 19 cờ còn pending_review; rà camera/LiDAR, sửa thật hoặc ghi lý do cụ thể |
| K2 Quang/L2 vòng 2 | Snapshot 55 hộp trên main, xác nhận giữ nguyên do Quang chuyển lại | Cục bộ 6 cờ còn pending_review; kiểm cả 9 hộp bổ sung từ K2 vòng 1, không dùng việc CSV giống nhau để suy 0 lỗi |
| Kiểm tra script và đánh giá nhóm | 7 luật; 27/27 kiểm thử; R1 đủ 67 audit, 10 T/K1; R2 đủ 10 T/K1 và 72 cờ | Hùng cung cấp audit/ghi chú kiểm đầy đủ để Trại tính chất lượng R2; chốt các ca FP còn chờ nhóm duyệt |
| Báo cáo cá nhân | v0 và `member_report_Trai_v1.md` cập nhật, mục tiêu 6/62 E8 → ≤4,84% | Tử số E8 R2 chưa có; chưa thể nhận đạt mục tiêu |

**Không cần chờ đủ file K1 để bắt đầu chạy QC nhóm nữa:** main đã có đủ 10 T/K1. Hiện đã chạy được cờ tự động; thiếu tập lỗi được xác nhận để chốt Precision/Recall.

## Kết quả QC hiện hành

- Vòng 1: **23 TP / 161 cờ**, **33 FN trên 56 lỗi có hộp**; Precision tối thiểu **14,29%**, Recall **41,07%**. 10 E5 được báo riêng; tính cả E5 trong phạm vi thì bao phủ **23/66 = 34,85%**.
- Vòng 2: **718 lượt hộp**, **72 cờ**: L1 38, L2 12, L3 2, L4 16, L5 4 trên hai bản T/K1 mỗi phần. Audit tổng hợp vẫn 0 dòng. Chỉ số chất lượng **null**, không kết luận giảm lỗi từ 161 xuống 72.
- File `trai_round2_readiness.json` đã cập nhật v1, không còn dùng mô tả L2 K1 “hiện bị trùng 101 hộp”. Bản L3 T v0 giữ lịch sử; gate v1 mới không đổi nhãn.

## Việc nhóm cần bàn giao, không phải riêng Trại tự xác nhận

1. **Hùng + người kiểm:** tổng hợp audit vòng 2 thật, bao gồm căn cứ các thay đổi K1 L3; nếu đã kiểm đầy đủ và không thấy lỗi thì lưu biên bản rõ phạm vi, không thêm lỗi giả.
2. **Hùng (K2 L4):** hoàn tất `r2_L4_K2.csv`, tệp K2 còn thiếu duy nhất. Các lượt review Dũng/Hương tự ghi là chưa đầy đủ vẫn cần kiểm bổ sung.
3. **Hương chủ trì QC5:** `qc5.csv`, `qc5-frames.csv`, `decision.md` hoặc `qc5.pdf`; Trại tham gia phần được giao. Kiểm mẫu và quét frame phải làm thật, không suy quyết định Release từ cổng QC.
4. **Hùng tổng hợp, cả nhóm cung cấp:** `member_report_v1.md` cấp nhóm và `present.pdf` đủ 5 slide. Trại đã có số liệu QC và báo cáo cá nhân để bàn giao.
5. **Coach + nhóm:** số đo Gold để viết `gold_report.md`; mỗi người làm exit ticket và nộp URL fork trên LMS theo hướng dẫn lớp.

Tự kiểm `python -m labkit --checkpoint submit` hiện còn thiếu các tệp ở mục trên. Checkpoint chỉ xác nhận cấu trúc, không chứng nhận nhãn đúng. Không tạo các tệp nghiệm thu giả chỉ để qua kiểm tra.

## Nội dung Trại có thể gửi nhóm trưởng/Hùng

Em đã cập nhật QC theo main d0d60c0: audit R1 đủ 67 dòng, 7 luật Conservative, TP 23, FN có hộp 33, 161 cờ; Recall 23/56 = 41,07%, Precision tối thiểu 23/161 = 14,29%. Báo riêng 10 E5, nếu tính cả E5 thì bao phủ 23/66 = 34,85%. Đã chạy đủ T/K1 R2: 718 lượt hộp, 72 cờ. Audit R2 đang trống nên chưa tính chất lượng/cải thiện. Em đã đồng bộ T L3 sang gate v1; hai lượt em kiểm L1/L2 còn 25 cờ cần xác minh. Nhờ Hùng tổng hợp audit/biên bản review thật, hoàn tất L4 K2 và lấy báo cáo cá nhân v1 của em để ghép. Nhóm vẫn cần QC5, Gold và slide cuối.
