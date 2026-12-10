# Báo cáo thành viên v0 · Hương

Ngày chốt: 10/12/2026. Người chốt: Hương.
Chỉ số và mục tiêu vòng 2 **theo hướng của Hùng** trong `member_report_v0.md` (nhánh `feat/hung-audit-r1-merged`, PR #15). Số mốc đã được xác minh lại trực tiếp từ `audit_log_r1.csv` (main, a7740c4) và snapshot trước khi ghi.

## Vai

| Vòng 1 | Vòng 2 |
| --- | --- |
| Tác giả L4 · K1 L3 | Tác giả L4 · K1 L2 · K2 L3 |

## Chỉ số và mục tiêu vòng 2 (đã chốt)

| Chỉ số | Mốc vòng 1 (đã xác minh) | Mục tiêu vòng 2 |
| --- | --- | --- |
| Lỗi bỏ lọt khi kiểm K1 (lỗi lượt kiểm tiếp theo tìm thấy trên bản mình xuất, tính trên 10 hộp, phạm vi 50 m) | K1 L3 bỏ lọt **4 lỗi / 63 hộp** `r1_L3_K1` = **0,63/10 hộp**: 2 E6 (s03f05 #5023, s03f25 #5050), 1 E3 (s03f45 #5067), 1 E2 (s03f55 #5078) — do K2 Hùng ghi | K1 L2: **≤ 0,30/10 hộp** (giảm ≥ 50%) |
| Lỗi E5 nặng (≤ 30 m) trên L4, phần tác giả | **1 ca**: s04f25 Cyclist thiếu (`missing_Cyclist_01`, 14,816 m) | **0 ca** |

Cách đo: giữ cùng định nghĩa, đơn vị và cơ sở so sánh hai vòng; mẫu số lấy từ snapshot thật của lượt, chưa có snapshot thì để `null` và không suy từ số vòng 1. Vòng 2 vai K1 chuyển từ L3 sang L2 — khi diễn giải kết quả phải ghi rõ đổi vai và đổi phần việc theo yêu cầu lab.

Lưu ý mốc L4: bảng của Hùng ghi "24 lỗi / 85 hộp" là phần **K1 của Hùng** tại L4; phần tác giả L4 của Hương là **25 lỗi / 86 hộp** `r1_L4_T` (19 E8, 2 E2, 3 E6, 1 E5), hai số này không dùng lẫn.

## Hành động vòng 2

1. Kiểm theo [DX-QUANG-01]: quét đủ 3 góc LiDAR + camera; soi riêng vật thiếu trong 30 m (E5).
2. Sửa đáy/kích thước theo [DX-QUANG-03]: ghi z tâm và h trước/sau; kiểm cả đáy và nóc trên Side/Front.
3. Chạy cổng QC (`checks.py` / `qc_handoff.py`) trước khi Save/chuyền máy.
4. Lượt T L4: bật lại đủ cờ `occluded` còn thiếu (19 ca E8 vòng 1 do Dũng ghi — nguyên nhân đã xác nhận là quên gắn cờ). Việc này không nằm trong chỉ số chính nhưng là điều kiện để L4 đủ chất lượng.
5. Giao kèm lượt K1 L2: ghi chú cho Quang về chênh lệch 9 hộp L2 (9 hộp E5 K1 thêm so với bản T).

## Trạng thái phụ thuộc (chưa xong)

- **Guideline vòng 2 chưa chốt nhóm (B3)**: các hành động 1–2 dẫn chiếu quy tắc DX-QUANG-* chỉ có trong `guideline_v1.md`; hiện Quang đề xuất v1, Trại ghi dùng v0, Dũng chưa phát ngôn. Cần nhóm chốt một bản trước lượt đầu.
- **Chờ Dũng**: `r1_L4_K2.csv` (đầu vào lượt T L4).
- Việc chốt mục tiêu này không thay cho xác nhận nhãn: các ca lỗi vòng 1 chỉ coi là đã xử lý sau khi kiểm thật và ghi bằng chứng.
