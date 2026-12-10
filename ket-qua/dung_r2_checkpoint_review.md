# Kiểm tra checkpoint và diff của Dũng

HEAD: c4adf8ea41196f76bacae2db5e8303a835f4a805

## Checkpoint

### round-1

Exit code: 0

```text
Đủ cấu trúc hồ sơ ở mốc round-1. Đối chiếu nội dung trước khi gửi.
```

### qc

Exit code: 1

```text
✗ thiếu decision.md hoặc qc5.pdf
✗ qc5.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\qc5.csv'
✗ qc5-frames.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\qc5-frames.csv'
✗ snapshots/r2_L3_K2.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\snapshots\\r2_L3_K2.csv'
✗ snapshots/r2_L4_K2.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\snapshots\\r2_L4_K2.csv'
✗ snapshots/r2_L5_K2.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\snapshots\\r2_L5_K2.csv'
```

### submit

Exit code: 1

```text
✗ thiếu decision.md hoặc qc5.pdf
✗ thiếu hoặc trống member_report_v1.md
✗ thiếu hoặc trống gold_report.md
✗ thiếu hoặc trống present.pdf
✗ qc5.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\qc5.csv'
✗ qc5-frames.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\qc5-frames.csv'
✗ snapshots/r2_L3_K2.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\snapshots\\r2_L3_K2.csv'
✗ snapshots/r2_L4_K2.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\snapshots\\r2_L4_K2.csv'
✗ snapshots/r2_L5_K2.csv: [Errno 2] No such file or directory: 'D:\\VinAI20K\\K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student\\ket-qua\\snapshots\\r2_L5_K2.csv'
```

## Đối chiếu dữ liệu và diff

- K1 L4 trùng nguyên byte với T: 82 hộp trên 6 frame.
- Nhật ký QC: đúng 29 dòng, 27 hộp, E2=6/E3=2/E6=1/E8=20.
- Audit cá nhân: header trùng template, không có dòng lỗi giả.
- Hash audit tổng hợp giữ nguyên; HEAD không đổi; không commit/push.
- git diff --check đạt. Sáu file được thêm mới (untracked), nên git diff thông thường chưa hiển thị các file này. Nội dung đã được kiểm tra trực tiếp bằng CSV/hash.

## File thêm mới

- ket-qua/snapshots/r2_L4_K1.csv
- ket-qua/dung_r2_qc_review.csv
- ket-qua/audit_log_r2_Dung.csv
- ket-qua/dung_r2_review.md
- ket-qua/dung_r2_review_manifest.json
- ket-qua/dung_r2_checkpoint_review.md

Checkpoint chỉ kiểm cấu trúc. Các phần thiếu của nhóm được giữ nguyên, không tạo QC5/Gold hoặc kết quả nghiệm thu giả.
