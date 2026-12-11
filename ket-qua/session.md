# Session · nhóm Shrimp (L3) · Day 24

- Ngày lab: 10/12/2026
- SEED coach cấp: không có. Coach chưa cấp danh sách nên Lead lấy 30 mã khác nhau từ frame đã dùng ở Day 13 (10), Day 14 (12 tập B, 2 tập A) và 6 frame chung buổi giảng Day 14. L1 = 6 frame chung, L2–L3 = tập B Day 14, L4 = 6 frame Day 13, L5 = 4 frame Day 13 + 2 frame Day 14 tập A
- Danh sách frame (`local/frames.txt`) SHA256: 5f5e1c68b58d0a9b2c46cb0f6e6e5cd75e6daa3452a892981885495c0a6df15a
- Thứ tự bí danh khi sinh lịch: TA TB TC TD TE
- Lệnh sinh lịch: `python scripts/session.py local/frames.txt TA TB TC TD TE --out ket-qua/schedule.csv`
- CVAT: 2.84.1, SDK 2.84.0, `http://localhost:8080` (dùng `localhost`, không dùng 127.0.0.1)
- Task CVAT theo máy từng người (ID chỉ có nghĩa trên máy đó): L1 TA task 35; L2 K1 (TC) task 69; L3 TC task 68; L5 TE task 22. L2 (TB), L4 (TD) và K1 L1 (TB) chưa ghi ID

## Ghi chú chốt vòng 1 (Lead)

- K2 của L2 (`r1_L2_K2.csv`, TD, 55 hộp) và K1 của L3 (`r1_L3_K1.csv`, TD, 104 hộp) được gộp **không có dòng audit** và không có hộp nào thay đổi so với nguồn. `checks.py` báo 37 cờ trên K1 của L3 (R_DAY 12, R_LECH 12, R_BUS 4, R_SIZE 5, R_LOP 3, R_NGUOC 1), chưa có cờ nào được ghi là nhầm hay là lỗi thật.
- Quyết định của Lead: giữ nguyên hai snapshot, không yêu cầu bổ sung audit. Hai lượt này được báo là **chưa có audit** trong `audit_log_r1.csv`; `script_eval` và QC5 phải tính theo đó, không suy ra recall từ hai lượt này.
