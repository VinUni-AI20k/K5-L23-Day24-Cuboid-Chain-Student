# Quyết định nghiệm thu QC 5 · Nhóm T12

- **Đầu mối QC 5:** `PDManh23`
- **Bộ snapshot khóa (v1):** `ket-qua/snapshots/r2_L1_K2.csv` .. `r2_L5_K2.csv`
- **Mốc commit / seed lấy mẫu:** `f36c946-v1-locked` / seed `2412`
- **Guideline áp dụng:** `guideline_v1.md`
- **Quyết định lô:** **Release**

## 1. Tổng hợp mẫu cuboid (`qc5.csv`)

| Chỉ số | Giá trị |
| --- | ---: |
| Số cuboid duy nhất đã kiểm | 60 |
| Phân bổ theo phần việc | L1: 14, L2: 11, L3: 10, L4: 13, L5: 12 |
| Lỗi nặng (`nang`) | 0 |
| Lỗi chính (`chinh`) | 0 (0.00%, khoảng tin cậy Wilson 95%: 0.0%–6.0%) |
| Lỗi nhẹ (`nhe`) | 0 |
| Ca chờ phân xử (`ambiguous_pending=yes`) | 0 |

## 2. Tổng hợp quét frame tìm thiếu vật (`qc5-frames.csv`)

| Chỉ số | Giá trị |
| --- | ---: |
| Số frame đã quét / danh sách chốt | 5 / 5 |
| Số frame có E5 đã xác minh | 0 / 5 |
| Phát hiện E5 nặng (≤ 30 m) | 0 |
| Phát hiện E5 chính (> 30–50 m) | 0 |
| Phát hiện chờ phân xử | 0 |

## 3. Căn cứ quyết định & hành động tiếp theo

- **Căn cứ:** Đủ hạn ngạch mẫu và lượt quét frame, không có lỗi nặng hoặc ca chờ, lỗi chính ≤ 5%.
- **Người ký xác nhận:** `PDManh23` (QA Lead · Nhóm T12)
