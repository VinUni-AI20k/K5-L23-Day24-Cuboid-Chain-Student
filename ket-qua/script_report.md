# Báo cáo QC toàn nhóm · Trại

Cập nhật 11/12/2026. Khóa nguồn main `d0d60c0500c539dd8bc8fd86e558ae636f6f87dd`; guideline vòng 1 v0, vòng 2 v1 theo xác nhận trực tiếp của Trại. Giữ nguyên 7 luật và profile Conservative, phạm vi tâm hộp ≤50 m.

## 1. Kết quả vòng 1 trên audit 67 dòng

Hùng đã bổ sung 9 E5 của Hương tại L2 vào audit chính thức qua [PR #20](https://github.com/dt2576/K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student/pull/20). Đã chạy lại đủ 10 snapshot T/K1, 30 frame, **729 lượt hộp trong 50 m**. Audit không trùng khóa, đúng vai trong lịch và giữ đủ 8 dòng cá nhân Trại.

- **TP theo audit: 23; FN theo audit có cuboid: 33; tổng cờ: 161.**
- **Recall = 23/56 = 41,07%; Precision tối thiểu = 23/161 = 14,29%.**
- 67 dòng gồm 56 lỗi gắn được cuboid, **10 E5 không có cuboid ở đầu vào trước kiểm**, và 1 E3 ngoài 50 m. Không bỏ mất 9 E5 mới chỉ vì số khớp không đổi.
- Nếu tính cả 10 E5 trong tập lỗi 50 m: **23/66 = 34,85%**, gồm 43 ca bỏ sót. Đây là tỷ lệ bao phủ mở rộng, khác recall 23/56 mà công cụ tính trên các lỗi có hộp.
- L2 K1 hiện đã đúng **46 hộp** trên main, bằng bản task52 đã review. Không còn dùng mô tả “main hiện có 101 hộp trùng” của báo cáo cũ.

Mốc 58 dòng trước đây là lịch sử; việc bổ sung audit không phải cải tiến thuật toán. Các số này là đối chiếu audit, chưa phải Gold. Không đồng nhất 138 cờ chưa khớp với 138 FP thật.

## 2. Bảy luật đang đo

Giữ nguyên `ket-qua/checks.py` trên main, SHA256 `4abefdefba71ff2a5cd34c9936985a6f56c34f1ce4a7b5d3c6f6a862553b64ad`. Script và ngưỡng không đọc audit để quyết định cờ.

| Luật | Mã | Điều kiện chính ở profile conservative | Hạn chế/cách kiểm lại |
| --- | --- | --- | --- |
| R_PTS | E6 | Dưới 5 điểm LiDAR trong hộp. | Vật thật xa hoặc bị che vẫn có thể ít điểm; so camera trước khi xóa. |
| R_DUP | E6 | Hai cuboid có IoU 3D >0,30; tính cả xoay yaw và giao theo z. | Gắn cờ hai hộp để kiểm; không tự chọn hộp để xóa. |
| R_DAY | E2 | Ước lượng mặt đường cục bộ bằng mặt phẳng robust, bỏ vùng trong hộp; độ lệch đáy >0,30 m + 2σ. | Từ chối khi thiếu ô nền, nền một phía, mặt phẳng yếu hoặc quá dốc. Vẫn cần kiểm Side/Front. |
| R_SIZE | E3 | Cụm điểm trên nền chứng minh một chiều ngang nhỏ hơn vật quá max(0,15 m; 20% chiều hộp), hoặc chiều cao lệch quá ngưỡng 20% kèm bất định nền/mái. | Điểm chỉ là phần nhìn thấy; không dùng mặt không quan sát được để kết luận hộp quá lớn. |
| R_CENTER | E7 | Cụm điểm đủ độ phủ hai biên và nhất quán theo hai lớp cao; lệch tâm theo trục >max(0,30 m; 20% chiều hộp). Bỏ ca che khuất. | Nhiều ca thưa điểm bị bỏ qua; không thay phép căn tâm bằng camera/Top. |
| R_YAW | E1 | Cụm dài đủ điểm, trục PCA ổn định giữa các mẫu và lớp cao; lệch trục hộp >30°. | Trục không phân biệt đầu/đuôi nên không bắt được mọi ca đảo 180°; xem camera. |
| R_OCCLUDED | E8 | Hộp occluded=0; vật phía trước có đủ điểm trong thể tích và chặn ≥35% lưới tia góc/độ cao. | Chỉ đề nghị bật thuộc tính, không tự tắt occluded=1. Khung rỗng hoặc hình dạng khác cuboid có thể tạo cờ nhầm. |

Các điều kiện chi tiết và ngưỡng kiểm độ tin cậy nằm trong mã nguồn được khóa ở trên. Các cờ là đề nghị mở kiểm, không phải xác nhận lỗi cuối cùng. E4 sai lớp và E5 thiếu vật vẫn cần người kiểm cùng lượt quét frame.

## 3. Kết quả theo phần và mã lỗi

| Phần | Audit có hộp | Cờ | TP | FN có hộp | E5 báo riêng | Precision tối thiểu | Recall có hộp |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| L1 | 22 | 53 | 7 | 15 | 0 | 13,21% | 31,82% |
| L2 | 0 | 4 | 0 | 0 | 9 | 0,00% | null |
| L3 | 10 | 24 | 3 | 7 | 0 | 12,50% | 30,00% |
| L4 | 24 | 40 | 13 | 11 | 1 | 32,50% | 54,17% |
| L5 | 0 | 40 | 0 | 0 | 0 | 0,00% | null |
| L1-L5 | 56 | 161 | 23 | 33 | 10 | 14,29% | 41,07% |

L2 hiện có 9 lỗi E5 trong audit, dù mẫu “audit có hộp” vẫn bằng 0. L5 không có dòng lỗi được cung cấp; không suy ra L5 không còn lỗi. Hai số trong ảnh phân công **13,21% và 31,82%** là riêng L1 (7/53 và 7/22), không phải toàn nhóm.

| Mã | Audit có hộp | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 1 | 0 | 0 | 0,00% | null |
| E2 | 4 | 22 | 2 | 50,00% | 9,09% |
| E3 | 5 | 6 | 0 | 0,00% | 0,00% |
| E6 | 9 | 4 | 1 | 11,11% | 25,00% |
| E7 | 4 | 0 | 0 | 0,00% | null |
| E8 | 33 | 129 | 20 | 60,61% | 15,50% |

E5 không được 7 luật phát hiện; danh sách 10 ca và bằng chứng audit nằm trong `qc_missing_objects_r1.csv`. R_YAW không phân biệt được đảo đầu 180°, R_OCCLUDED chủ yếu đề nghị bật và không bắt đầy đủ ca cần tắt, E4 vẫn cần camera/người kiểm. Không đổi ngưỡng chỉ để làm đẹp số đo.

## 4. Xác minh FP và giới hạn

Giữ nguyên hồ sơ đã đối chiếu **138 cờ theo 83 ca**: 4 cờ E3 được Codex đánh giá nhầm trên 2 vật, 87 cờ có cơ sở giữ, 47 chưa đủ bằng chứng. Chờ nhóm ký duyệt. Không cộng 87 ca thành TP mới, không tính precision đầy đủ từ tập này và không sửa audit thay Hùng.

Hai ví dụ FP: s01f15 #4673 (T/K1), s03f35 #5363 T / #5056 K1. R_SIZE lấy lẫn điểm nền vào cụm người. Xem `fp_review_r1.md`, `fp_verified_r1.csv`, `fp_evidence_r1.json`. `FP_verified_min=4` là kết luận kiểm có hỗ trợ công cụ đang chờ duyệt; tổng FP và TN chưa xác định.

Các ví dụ mô phỏng trong `tests/test_qc_round1.py` bao gồm hộp trùng, lệch tâm, lệch trục 50°, che khuất, vật thật thưa điểm, khung rỗng và ca ngược đầu 180°. Không cộng ví dụ mô phỏng vào số đo VF. Bộ kiểm thử hiện tại **27/27 đạt** với `PYTHONUTF8=1`.

## 5. Vòng 2: đã chạy QC, chưa có audit để chốt chất lượng

Đủ 10 T/K1 L1–L5 trên main; đã chạy trên dữ liệu VF thật theo cùng 7 luật. Xem `script_eval_r2.json`, `flags_eval_r2.csv`, `qc_group_status_r2.json`. Audit vòng 2 còn 0 dòng; **Precision/Recall, TP/FP/FN chất lượng vòng 2 để null**, không gọi mọi cờ là FP hoặc coi dữ liệu không lỗi.

Hồ sơ K2 L3 ghi mới kiểm một phần và K2 sao nguyên K1; Dũng cũng ghi giới hạn review trực quan L1/L4/L5. Cổng ready_to_handoff không thay hoàn tất kiểm người. Cần Hùng tổng hợp audit thật hoặc biên bản không phát hiện lỗi từ từng lượt sau khi review đầy đủ, rồi đo lại. Giảm số cờ tự động không phải bằng chứng giảm lỗi thật.

## 6. Nguồn, tái chạy và bàn giao

Audit SHA256 `6e63d1fec5266f5b393144f9b6bc42f48eaed03a020a69e4d77029660ab7460c`; code SHA256 `4abefdefba71ff2a5cd34c9936985a6f56c34f1ce4a7b5d3c6f6a862553b64ad`. `qc_input_manifest.json` ghi nguồn Git của code/audit/lịch/từng CSV và hash BIN 30 frame; `audit_sources_r1.json` ghi 67 dòng và 8 dòng cá nhân Trại. Dữ liệu VF giữ cục bộ.

```powershell
$env:PYTHONUTF8="1"
$env:QC_PROFILE="conservative"
py -3.13 -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --round 1 --out local/script_eval_r1.json --flags-out local/flags_eval_r1.csv
py -3.13 -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r2.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule_r2.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --round 2 --out local/script_eval_r2_raw.json --flags-out local/flags_eval_r2.csv
py -3.13 -X utf8 -m unittest discover -s tests
```

Với audit vòng 2 trống, công cụ gốc trả precision tối thiểu bằng 0 theo tập đối chiếu rỗng; hồ sơ bàn giao biểu diễn chỉ số chất lượng là **null** và giữ kết quả gốc để đối chiếu, không diễn giải 0 đó thành độ chính xác đo được. Khi audit được bổ sung, tính lại tử số/mẫu số theo đúng snapshot T/K1 trước sửa. Hướng dẫn cổng QC: `qc_round2_handoff.md`; việc còn lại của Trại: `kiem-tra-hoan-thanh-Trai.md`.
