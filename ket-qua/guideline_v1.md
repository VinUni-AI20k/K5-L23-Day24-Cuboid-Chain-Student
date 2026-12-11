# Guideline v1 · 999DoaHong · Day 24

**Phiên bản dùng để mô phỏng trên LiDAR.** Tác giả và frame giữ nguyên, K1/K2 đổi vai theo lịch vòng 2. Giữ nguyên sáu Rule ID, năm lớp, dạng Shape và phạm vi tâm hộp ≤50 m của [guideline v0](guideline_v0.md). Hồ sơ hiện có chưa ghi nhận biểu quyết nhóm cho các thay đổi nghiệp vụ.

| Đề xuất | Trạng thái | Áp dụng trong v1 |
| --- | --- | --- |
| ĐX-01 · Kiểm nền cục bộ | Duyệt cho lượt mô phỏng theo yêu cầu người dùng | Thêm bước đo và ghi bằng chứng cho R-999DOAHONG-04. Ngưỡng E2 vẫn là độ lệch đáy >0,30 m. |
| ĐX-02 · Xác nhận hộp ít điểm | Chờ nhóm duyệt | Giữ R-999DOAHONG-02 của v0. Cờ điểm thưa dẫn đến đối chiếu camera trước khi kết luận E6. |
| ĐX-03 · Rà vật có thể thiếu sau xóa hộp | Chờ nhóm duyệt | Giữ R-999DOAHONG-02 của v0. Danh sách LiDAR đưa ứng viên vào hàng chờ phân xử E5. |

## Cổng QC vòng 2

1. Dùng các điểm trong vành cách mép footprint 0,35–1,45 m, lấy điểm thấp nhất mỗi ô 0,35 m. Mặt phẳng nền phải có ≥24 ô nằm trong sai số 0,10 m, mỗi góc phần tư có ≥3 ô, RMS ≤0,08 m và độ dốc ≤0,18 m/m.
2. Khi lệch đáy quá ngưỡng của lượt và ≤0,85 m, chỉ dịch theo trục z nếu hộp có ≥12 điểm thân và phương án mới giữ ≥85% các điểm đó. Ghi đáy trước, cao độ nền, số ô và RMS trong audit. Ca chưa đủ điều kiện sửa được chuyển sang kiểm Side.
3. Vòng 1 dùng ngưỡng tự sửa 0,50 m ở K1 và 0,42 m ở K2. Vòng 2 lần lượt dùng 0,36 m, 0,32 m và 0,30 m ở T, K1 và K2. Các ngưỡng này giới hạn thao tác tự sửa theo lượt. Phân loại E2 và chỉ số so sánh vẫn dùng 0,30 m ở cả hai vòng.
4. Chạy đủ sáu luật khi xuất từng bản T/K1/K2. Với cờ còn lại, đối chiếu đúng frame và ID. Kiểm camera hoặc CVAT để xác nhận đầu đuôi, lớp, che khuất và vật thiếu trước khi nghiệm thu.
