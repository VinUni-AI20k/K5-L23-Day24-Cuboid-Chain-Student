# Báo cáo script QC vòng 1 của Trại

Cập nhật ngày 2026-12-10. Người phụ trách đo: Trại (`Trai`).

## 1. Kết quả trên audit chính thức

Hùng (`hungcuday`) đã tổng hợp `audit_log_r1.csv` gồm **58 dòng**, commit [166c74c](https://github.com/dt2576/K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student/commit/166c74c0dfda0e5246805dd446d40c1e935abf4c), được merge vào main qua [PR #14](https://github.com/dt2576/K5-L23-Day24-NguyenTanDung-2A202603031-Cuboid-Chain-Student/pull/14). Lần đo này khóa đầu vào tại main `a7740c42426a81a4cf06a5fba1bc53d66c19f16e`. Bảng audit tạm 34 dòng chỉ giữ làm lịch sử, không dùng để tính các số dưới đây.

Đã chạy `scripts/script_eval.py` trên đủ **10/10 snapshot T/K1**, 30 frame, **729 lượt hộp-snapshot trong 50 m**, bằng dữ liệu VF thật và profile `conservative`:

- Audit có 58 dòng, không trùng khóa lỗi, đủ 13 cột và đủ 8 dòng audit cá nhân Trại. Có **56 lỗi gắn được với cuboid trong phạm vi đo**.
- **23 lỗi khớp audit / 161 cờ duy nhất**.
- **Recall trên lỗi gắn được cuboid = 23/56 = 41,07%.**
- **Precision tối thiểu theo audit = 23/161 = 14,29%.**
- Khớp E2: 2, E6: 1, E8: 20. Trong 8 E8 Trại ghi khi kiểm Dũng, script bắt **7/8**.

Hai dòng không nằm trong mẫu số recall của công cụ: E3 của Bus `s03f45 #5067` ở khoảng 64,8 m và E5 `s04f25 missing_Cyclist_01` chưa có cuboid. E5 nằm trong 50 m nhưng 7 luật hiện tại không tìm vật thiếu; vẫn giữ nguyên dòng này trong audit và báo riêng. Nếu tính cả E5 như một ca bỏ sót trong tập lỗi 50 m, tỷ lệ bao phủ là **23/57 = 40,35%**. Không diễn giải recall 41,07% thành tỷ lệ bắt được mọi loại lỗi.

Đây là phép đối chiếu audit, chưa phải Gold. 138 cờ còn lại chưa có audit tương ứng. Lượt đối chiếu camera/LiDAR bổ sung phân loại 4 cờ E3 nhầm, 87 cờ có cơ sở giữ và 47 cờ chưa đủ bằng chứng; các kết luận mới chờ nhóm ký duyệt, xem fp_review_r1.md. `da_sua=khong` trong audit vẫn là lỗi thật để đo trên đầu vào trước lượt kiểm; lần chạy này không sửa annotation.

So với lần đo thử 34 dòng, số cờ vẫn là 161 vì giữ cùng code, profile và các bản T/K1 có ý nghĩa tương ứng. Audit chính thức bổ sung 13 ca khớp ở L4, nâng số khớp từ 10 lên 23. Đây là thay đổi tập audit đối chiếu, **không phải cải thiện thuật toán hoặc kết quả vòng 2**.

Tệp kết quả: `script_eval_r1.json`, `flags_eval_r1.csv`, `audit_report_r1.json`. Nguồn và hash: `audit_sources_r1.json`, `qc_input_manifest.json`. Các ví dụ: `qc_examples.csv`.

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

## 3. Đầu vào và lựa chọn snapshot

Audit chính thức lấy nguyên từ main, SHA256 `20874c06560c7cf2c23044714c42ed4745aa129b709abdc5732b06d95547bfdb`. Không sửa mã lỗi, nguồn PL/T, ghi chú hoặc thứ tự dòng. Có 48 dòng nguồn PL và 10 dòng nguồn T. Bốn dòng Quang từng để trống nguồn nay đã được audit chính thức điền T; báo cáo lấy theo bản nhóm, không còn ghi chờ xác minh các trường này.

Tất cả nguồn nằm trên main `a7740c42426a81a4cf06a5fba1bc53d66c19f16e`. Dùng chín snapshot T/K1 đúng đường dẫn gốc. Riêng **L2 K1 lấy `snapshots/doi-chieu/r1_L2_K1_task52.csv` (46 hộp)**, đổi tên tệp trong thư mục chạy cục bộ thành `r1_L2_K1.csv`. Đây là bản Trại đã kiểm, dữ liệu bằng bản L2 T. File gốc `snapshots/r1_L2_K1.csv` trên main có 101 hộp: ghép hai phiên bản ID của cùng cảnh, trong đó 46 hàng hình học lặp. Đưa cả file đó vào phép đo sẽ tạo các cờ trùng vật và làm sai mẫu số precision. Không sửa file nguồn nhóm trong lần cập nhật này; nhóm cần chốt một bản K1 duy nhất trước nghiệm thu.

L3 K1 trên main đã dùng đúng ID task 46, khớp các dòng Hùng kiểm lượt 3. Audit Hương lượt 2 dùng ID trên T. Đã đối chiếu frame/ID đúng phiên bản, không suy ID từ K2.

| Snapshot chạy | Tổng hộp trong CSV | Hộp trong 50 m |
| --- | ---: | ---: |
| r1_L1_T.csv | 101 | 100 |
| r1_L1_K1.csv | 98 | 97 |
| r1_L2_T.csv | 46 | 44 |
| r1_L2_K1.csv | 46 | 44 |
| r1_L3_T.csv | 64 | 62 |
| r1_L3_K1.csv | 63 | 61 |
| r1_L4_T.csv | 86 | 86 |
| r1_L4_K1.csv | 85 | 85 |
| r1_L5_T.csv | 75 | 75 |
| r1_L5_K1.csv | 75 | 75 |
| **Tổng lượt hộp** | **739** | **729** |

Quy tắc đo: audit lượt 2 đối chiếu **T**, lượt 3 đối chiếu **K1**. Mỗi khóa `(snapshot, frame, ID, mã lỗi)` tính một lần. Vẫn chạy L2 và L5 dù không có dòng audit cho các phần đó để giữ đủ mẫu số cờ. Không dùng K2 vì lỗi có thể đã được sửa sau lượt kiểm. Mẫu số 0 ghi `null`.

Manifest ghi hash Git của code, audit, lịch, từng snapshot và hash dữ liệu LiDAR của 30 frame. Dữ liệu chạy được kiểm bằng nguồn Git sau khi chuẩn hóa CRLF/LF; dữ liệu VF chỉ nằm cục bộ.

## 4. Kết quả theo mã và theo luật

| Mã | Lỗi audit đo được | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 1 | 0 | 0 | 0/1 = 0,00% | null |
| E2 | 4 | 22 | 2 | 2/4 = 50,00% | 2/22 = 9,09% |
| E3 | 5 | 6 | 0 | 0/5 = 0,00% | 0/6 = 0,00% |
| E6 | 9 | 4 | 1 | 1/9 = 11,11% | 1/4 = 25,00% |
| E7 | 4 | 0 | 0 | 0/4 = 0,00% | null |
| E8 | 33 | 129 | 20 | 20/33 = 60,61% | 20/129 = 15,50% |
| **Tổng** | **56** | **161** | **23** | **23/56 = 41,07%** | **23/161 = 14,29%** |

E5 không có cuboid nên được công cụ ghi ngoài mẫu, không xuất hiện trong bảng theo mã ở trên. Một E3 ngoài 50 m cũng được ghi riêng trong JSON.

| Luật | Cờ | Khớp audit | Precision tối thiểu |
| --- | ---: | ---: | --- |
| R_PTS | 4 | 1 | 1/4 = 25,00% |
| R_DUP | 0 | 0 | null |
| R_DAY | 22 | 2 | 2/22 = 9,09% |
| R_SIZE | 6 | 0 | 0/6 = 0,00% |
| R_CENTER | 0 | 0 | null |
| R_YAW | 0 | 0 | null |
| R_OCCLUDED | 129 | 20 | 20/129 = 15,50% |

R_OCCLUDED bắt **20/33 = 60,61%** số E8 trong audit. Các ca khớp theo phần: L1 7, L3 3, L4 13. R_DAY bắt hai E2 L4, R_PTS bắt một E6 L4. E1/E3/E7 chưa có ca khớp trong audit này. R_YAW chỉ xác định trục nên có thể bỏ sót đảo đầu 180°; R_OCCLUDED chỉ đề nghị bật thuộc tính nên không bắt ca đang bật sai cần tắt. Không đổi ngưỡng dựa vào kết quả này.

`scripts/audit_report.py` cũng đã chạy trên nguyên 58 dòng và lưu `audit_report_r1.json`. Công cụ này thống kê nguồn lỗi tác giả và lỗi còn sau K1, không lọc 50 m; vì vậy số liệu đó không dùng thay mẫu số 56 của phép đo QC.

## 4a. TP, FP và FN theo phần việc

Trong phép đối chiếu này, TP là cờ trùng khóa `(snapshot, frame, ID, mã lỗi)` với audit; FN là lỗi audit có cuboid trong 50 m nhưng không được cắm cờ. FP thật phải là cờ đã được kiểm bằng camera/LiDAR và xác nhận sai. Chưa có số FP thật của toàn bộ bộ đo, nên để `FP_verified=null`, không ghi bằng 0.

| Phần | Audit đo được | Cờ | TP theo audit | FN theo audit | Cờ chưa khớp | Precision tối thiểu | Recall theo audit |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| L1 | 22 | 53 | 7 | 15 | 46 | 13,21% | 31,82% |
| L2 | 0 | 4 | 0 | 0 | 4 | 0,00% | null |
| L3 | 10 | 24 | 3 | 7 | 21 | 12,50% | 30,00% |
| L4 | 24 | 40 | 13 | 11 | 27 | 32,50% | 54,17% |
| L5 | 0 | 40 | 0 | 0 | 40 | 0,00% | null |
| L1-L5 | 56 | 161 | 23 | 33 | 138 | 14,29% | 41,07% |

Hai số trong ảnh phân công, **13,21% precision và 31,82% recall**, là kết quả riêng L1: 7/53 và 7/22. Số tổng L1–L5 là 23/161 và 23/56. Không gộp hoặc lấy trung bình các phần trăm theo phần.

L2/L5 không có lỗi trong audit cung cấp, nên recall là `null`. Precision tối thiểu bằng 0 theo audit không có nghĩa toàn bộ cờ của hai phần này là sai. Nếu tạm giả định audit đầy đủ, có thể gọi 138 cờ chưa khớp là FP đối chiếu; giả định này chưa được xác minh nên báo cáo không gọi đó là FP đã xác nhận. TN không xác định vì chưa có tập nhãn đúng/sai đầy đủ cho từng cặp cuboid/mã lỗi.

Các bảng có thể kiểm từng dòng:

- `qc_metrics_by_part_r1.csv` và `qc_confusion_r1.json`: số đếm và định nghĩa.
- `qc_missed_audit_r1.csv`: 33 FN theo audit. E5 chưa có cuboid được báo riêng; tính cả ca này trong 50 m thì có 34 ca bỏ sót trên 57 lỗi.
- `qc_unmatched_review_r1.csv`: đã rà 138 cờ theo 83 ca cảnh/mã lỗi, ghi 4 `co_nham`, 87 `co_co_so_giu` và 47 `chua_du_co_so`. Mỗi dòng nối với quan sát/hash nguồn trong `fp_evidence_r1.json`. Codex thực hiện đối chiếu bằng công cụ; chờ nhóm ký duyệt. Không dùng các kết luận này để tự sửa audit chính thức.

Ví dụ mở các cờ chưa khớp trên đúng bản K1 L1:

```powershell
py -3.13 -X utf8 scripts/bev_viz.py ket-qua/qc_unmatched_review_r1.csv --snapshot local/qc_inputs/r1_official_a7740c4/r1_L1_K1.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --checks ket-qua/checks.py --out local/qc_review/r1_L1_K1
```

Giữ ảnh VF/BEV cục bộ. Những cờ đúng mới xác minh cần được chủ audit bổ sung vào bản audit tiếp theo rồi đo lại, ghi rõ đổi phiên bản dữ liệu đối chiếu.

## 5. Ví dụ kiểm chứng

`qc_examples.csv` giữ ba E8 L1 K1 `s01f45 #4737`, `#4744`, `#4761`: audit Trại ghi đã sửa, K1 có occluded=0 và K2 có occluded=1. Bổ sung ba ca khớp audit chính thức ở L4 K1:

| Frame/ID | Luật/mã | Bằng chứng trong audit chính thức |
| --- | --- | --- |
| s04f05 #3465 | R_DAY / E2 | Audit Dũng ghi đáy cao hơn mặt đường cục bộ, chưa sửa annotation. |
| s04f15 #3489 | R_PTS / E6 | Audit Dũng xác nhận hộp ma bằng camera và LiDAR, chưa sửa annotation. |
| s04f05 #3462 | R_OCCLUDED / E8 | Audit Dũng ghi xe bị che nhưng occluded=0, chưa sửa annotation. |

Đây là các ca khớp audit đã có; lần cập nhật báo cáo không tuyên bố đã kiểm bằng mắt lại các ảnh gốc của Dũng.

Các ca tự tạo được lưu riêng, không cộng các ca dưới đây vào số đo VF:

| Ca tự tạo | Sự thật đặt trước | Kết quả script |
| --- | --- | --- |
| SYN-DUP | Hai nhãn chồng 3D cho cùng vật mô phỏng | R_DUP/E6, bắt đúng |
| SYN-CENTER | Tâm vật cách tâm hộp 1,50 m, có cụm điểm đủ độ phủ | R_CENTER/E7, bắt đúng |
| SYN-YAW | Trục vật dài quay 50° so với yaw hộp | R_YAW/E1, bắt đúng |
| SYN-OCC | Vật đục ở 10 m che vật ở 20 m, thuộc tính đang tắt | R_OCCLUDED/E8, bắt đúng |
| SYN-SPARSE | Vật thật chỉ có 4 điểm trả về | R_PTS/E6: cờ nhầm do thưa điểm |
| SYN-OPENFRAME | Tia nhìn đi qua khoảng trống của vật dạng khung, nhưng cuboid phía trước bao cả khoảng rỗng | R_OCCLUDED/E8: cờ nhầm do xấp xỉ vật bằng hộp |
| SYN-REVERSE | Vật đảo hướng 180° nhưng giữ cùng trục hình học | R_YAW không báo: ca bỏ sót đã biết, cần camera |

Các ca này chạy được trong `tests/test_qc_round1.py`, có cả ca âm tính: hai hộp tách theo z, vật đúng tâm và hộp đã bật che khuất. Không dùng Gold hoặc danh sách lỗi audit trong thân các luật.

## 6. Lệnh tái chạy

Chạy từ gốc repo sau khi checkout bản nguồn đã nêu. Chuẩn bị thư mục cục bộ bằng bản T/K1 của nhóm, thay riêng L2 K1 bằng bản task 52:

```powershell
$inputDir = "local/qc_inputs/r1_official_a7740c4"
New-Item -ItemType Directory -Force -Path $inputDir | Out-Null
foreach ($part in @("L1", "L2", "L3", "L4", "L5")) {
    foreach ($stage in @("T", "K1")) {
        Copy-Item -LiteralPath "ket-qua/snapshots/r1_${part}_${stage}.csv" -Destination $inputDir
    }
}
Copy-Item -LiteralPath "ket-qua/snapshots/doi-chieu/r1_L2_K1_task52.csv" -Destination "$inputDir/r1_L2_K1.csv" -Force
$env:PYTHONUTF8 = "1"
$env:QC_PROFILE = "conservative"
py -3.13 -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/audit_log_r1.csv --snapshots $inputDir --schedule ket-qua/schedule.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --round 1 --flags-out local/flags_eval_r1_recheck.csv --out local/script_eval_r1_recheck.json
py -3.13 -X utf8 scripts/audit_report.py ket-qua/audit_log_r1.csv --schedule ket-qua/schedule.csv --out local/audit_report_r1_recheck.json
```

Mốc chạy: Python 3.13, NumPy 2.5.2. JSON nguyên bản công cụ làm tròn tỷ lệ đến ba chữ số thập phân (`0.411`, `0.143`); phần trăm trong báo cáo tính trực tiếp từ tử số/mẫu số. Các trường nguồn/hash và ba luật không phát cờ được bổ sung trong JSON bàn giao, không thay số đếm công cụ.

## 7. Kiểm tra và phần tiếp theo

Đã kiểm cấu trúc CSV, vai theo lịch, không trùng khóa audit, 8 dòng cá nhân Trại trùng bản đã bàn giao, nguồn PL/T đủ, hash đầu vào, frame/ID theo đúng lượt và đối chiếu độc lập số khớp/cờ từ CSV với JSON. Chạy lại cả `script_eval.py` và `audit_report.py` trên dữ liệu thật. Code QC và nhãn không đổi trong lần cập nhật này.

Hồ sơ này là kết quả **vòng 1 trên audit chính thức**. Nhóm giữ nguyên guideline vòng 1, phạm vi 50 m cho các lượt tiếp theo theo xác nhận của Trại. Chưa có số đo vòng 2 trong báo cáo này. Mục tiêu cá nhân vẫn là rà cả bật/tắt sai occluded, lấy mốc 6/62 hộp E8 trên L3 T (9,68%) và đo lại cùng phạm vi khi có snapshot/audit vòng 2 thực tế.

## 8. Bàn giao script thống nhất cho vòng 2

Hướng dẫn dùng chung cho cả năm thành viên, cấu hình khóa `conservative`, lệnh chạy theo vai và cách ghi `co_bi_script_co` nằm trong `qc_round2_handoff.md`. `checks.py` và `qc_handoff.py` giữ nguyên. Hồ sơ đã chuẩn bị trên nhánh `trai`, cần nhóm review/merge trước khi tất cả cùng dùng. Chưa có bằng chứng cả nhóm đã chạy QC trên snapshot vòng 2 thực tế.

Kiểm tra gói bàn giao bổ sung: `py -3.13 -X utf8 -m unittest discover -s tests -v` đạt **27/27** kiểm thử có sẵn. Đã đối chiếu các bảng theo phần với tổng 23 TP, 33 FN và 138 cờ chưa khớp; các dòng thiếu bằng chứng không được ép thành FP. Lượt kiểm ảnh bổ sung và giới hạn số FP xem mục 9.

## 9. Kết quả xác minh FP bằng dữ liệu thật

Đã xem toàn bộ 138 cờ chưa khớp, theo 83 ca cảnh/mã lỗi. Kết luận kiểm bằng công cụ: **4 cờ E3 nhầm trên 2 vật**, 87 cờ có cơ sở giữ, 47 cờ còn chưa đủ bằng chứng. Nhóm review/ký duyệt các kết luận này trước khi bổ sung audit. Hai FP là s01f15 #4673 (T/K1) và s03f35 #5363 trên T / #5056 trên K1. R_SIZE lẫn điểm nền vào cụm của người.

Xem `fp_review_r1.md`, `fp_verified_r1.csv`, `fp_review_summary_r1.json` và `fp_evidence_r1.json`. Chạy `review_fp_examples.py` để tái hiện ảnh chiếu cụm và thông số cục bộ. Ảnh VF/BEV không được đưa vào commit. Giữ nguyên chỉ số audit 23/56 và 23/161, không suy precision đầy đủ từ lượt phân loại này.
