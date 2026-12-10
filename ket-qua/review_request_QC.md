# Nội dung gửi nhóm trưởng review bộ QC

Anh Dũng và Hùng ơi, em đã hoàn thiện hồ sơ Script Engineer trên nhánh `trai`, nhờ anh và Hùng review rồi merge bộ QC giúp em:

- Giữ nguyên 7 luật QC, cấu hình conservative, phạm vi 50 m. Đã đánh giá đủ L1–L5 trên audit chính thức 58 dòng: 23 TP theo audit, 33 FN, 161 cờ; precision tối thiểu 14,29%, recall trên lỗi có cuboid 41,07%.
- Đã rà camera/LiDAR cho 138 cờ chưa khớp, theo 83 ca cảnh/mã lỗi. Lượt kiểm có hỗ trợ Codex kết luận 4 cờ E3 nhầm trên 2 vật: s01f15 #4673 (T/K1), s03f35 #5363 trên T và #5056 trên K1. Cụm điểm đo kích thước bị lẫn nền. Có bảng quan sát, hash nguồn và lệnh tái hiện để nhóm kiểm lại.
- 87 cờ có cơ sở giữ và 47 cờ còn thiếu bằng chứng được ghi riêng; em không coi cả 138 cờ là FP và không đổi chỉ số audit chính thức. Nhờ nhóm ký duyệt các kết luận kiểm ảnh trước khi bổ sung audit.
- Đã sửa L2 K1 về đúng bản 46 hộp khớp file em bàn giao và bản Quang đã sửa, tránh bản gộp 101 hộp. Kết quả QC không đổi vì trước đó đã đo bằng đúng bản 46 hộp.
- Kiểm tra 27/27 đạt; hai ví dụ FP tái hiện được bằng script chẩn đoán. Có hướng dẫn dùng chung ở vòng 2 và cách xử lý/giải trình cờ trước khi chuyền. Các ảnh VF/BEV chỉ giữ cục bộ, không đưa lên Git.

Link review/merge:
https://github.com/dt2576/K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student/compare/main...trai

Các file cần xem:
1. ket-qua/script_report.md — kết quả và giới hạn phép đo.
2. ket-qua/fp_review_r1.md — hai ca FP, số cờ đã rà và các ca còn mơ hồ.
3. ket-qua/fp_verified_r1.csv và fp_evidence_r1.json — từng khóa cờ và nguồn chứng cứ.
4. ket-qua/qc_round2_handoff.md — cách cả nhóm dùng QC vòng 2.
5. ket-qua/L2_K1_integrity.md — nguồn và bản sửa L2 K1.

Nhờ anh/Hùng kiểm hai ca FP và bản L2 K1 trước khi merge. Sau merge, nhóm dùng cùng một bản checks.py; các thay đổi guideline/ngưỡng khác cần chốt mốc áp dụng riêng để số đo giữa hai vòng so sánh được.
