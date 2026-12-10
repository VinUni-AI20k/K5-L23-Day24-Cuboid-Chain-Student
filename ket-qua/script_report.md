# Báo cáo đo thử script QC vòng 1 · Trại · Day 24

Ngày lập: 2026-12-10. Người tổng hợp và đo: Trại (`Trai`).

**Trạng thái: đo thử trên bảng audit tạm, chờ audit tổng hợp chính thức do Hùng chốt.** Trại bàn giao audit cá nhân qua `audit_r1_Trai.csv`; sau khi Hùng đẩy audit nhóm lên Git, lấy đúng bản đó về, chạy lại script và cập nhật report. Các số bên dưới giữ nguyên cho bộ đầu vào đo thử đã ghi hash.

## 1. Mã nguồn và kết quả

Báo cáo dùng đúng **7 luật trong `ket-qua/checks.py` trên main**, mốc `a4e00a8a56080b5f0a29f122de638e3d6f9bde02`, profile **conservative**. Không thay code nhóm khi chuẩn bị hồ sơ này. SHA256 mã nguồn Git: `4abefdefba71ff2a5cd34c9936985a6f56c34f1ce4a7b5d3c6f6a862553b64ad`.

Đã chạy lại bằng `scripts/script_eval.py` của lab trên **đủ 10/10 snapshot T/K1** và dữ liệu VF thật:

- 729 lượt hộp-snapshot trong 50 m; một hộp có thể xuất hiện ở nhiều lượt, không phải 729 vật duy nhất.
- Audit tổng hợp có 34 dòng. Đối chiếu được 33 lỗi; một E3 của Bus s03f45 #5067 ở khoảng 64,8 m nằm ngoài phạm vi, được báo riêng.
- Script khớp **10 lỗi audit / 161 cờ duy nhất**.
- **Recall = 10/33 = 30,30%.**
- **Precision tối thiểu theo audit = 10/161 = 6,21%.**
- Cả 10 ca khớp thuộc E8: recall E8 **10/14 = 71,43%**. Trong 8 ca E8 Trại ghi ở L1, luật bắt được **7/8**.

Đây là số đo đối chiếu audit nhóm cung cấp, chưa phải Gold. Cờ không khớp audit cần mở lại để xác minh; không mặc định cả 151 cờ còn lại đều sai. Kết quả chưa đủ để dùng script tự sửa, xóa nhãn hoặc nghiệm thu cả lô.

Tệp đi kèm: `script_eval_r1.json`, `flags_eval_r1.csv`, `measurement_inputs/r1/audit_log_r1_trial.csv`, `audit_sources_r1.json`, `qc_input_manifest.json`, `qc_examples.csv`, `review_notes_r1.md`.

## 2. Bảy luật đang đo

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

## 3. Đầu vào và audit

| Nguồn | Mốc Git | Tệp dùng |
| --- | --- | --- |
| main | a4e00a8a56080b5f0a29f122de638e3d6f9bde02 | Các bản T/K1 sẵn có và nhật ký Hùng |
| quang | 654171d34e20cd57729bb0c988ea39816a45b20a | L2 K1 đúng, 46 hộp, do Trại chỉ định |
| huong | c9d04d688952d5bd9651e06dfa77ced9c6d604b1 | L3 K1 và các dòng audit của Hương |
| File Trại cung cấp | SHA256 trong audit_sources_r1.json | Audit L1 và snapshot bàn giao đã xác nhận |

L2 K1 được sửa về bản 46 hộp Trại xác nhận, có cùng dữ liệu với L2 T; bản 55 hộp khác ID trên main trước đó không được dùng để đo lượt này. L3 K1 được lấy nguyên dữ liệu từ nhánh Hương, không tự dựng từ K2. Hai file này có trong nhánh bàn giao để tái chạy phép đo.

| Snapshot | Lượt hộp trong 50 m |
| --- | ---: |
| r1_L1_K1.csv | 97 |
| r1_L1_T.csv | 100 |
| r1_L2_K1.csv | 44 |
| r1_L2_T.csv | 44 |
| r1_L3_K1.csv | 61 |
| r1_L3_T.csv | 62 |
| r1_L4_K1.csv | 85 |
| r1_L4_T.csv | 86 |
| r1_L5_K1.csv | 75 |
| r1_L5_T.csv | 75 |
| **Tổng** | **729** |

Audit 34 dòng gồm 22 dòng file Trại gửi, 5 dòng Hùng và 7 dòng mới Hương; đã bỏ các bản lặp của cùng dòng L4. Sáu dòng E8 ở nguồn Hương thiếu dấu nháy đóng trong cột ghi_chu: chỉ sửa định dạng CSV để đọc đúng trường. Tiền tố nhắc mã chat riêng được đổi thành lời dẫn audit được cung cấp; giữ nguyên quan sát, mã lỗi, ID, vai, mức và trạng thái sửa. Nguồn và thao tác chuẩn hóa được ghi trong `audit_sources_r1.json`.

Bốn dòng Quang kiểm Dũng còn thiếu `nguon_loi`: s01f35 #4713 E3/E2, s01f35 #4716 E7, s01f45 #4761 E7. Giữ chờ Quang xác minh PL/T; không điền thay. Những dòng này vẫn đối chiếu được frame/ID/mã lỗi; việc chưa chốt quy nguồn không đổi phép đếm cờ. Đây là phần cần review trước khi nhóm chốt hồ sơ cuối.

Quy tắc đo: audit lượt 2 đối chiếu snapshot **T**, lượt 3 đối chiếu **K1**. Không dùng K2 vì lỗi đã được sửa ở đó. Mỗi khóa `(snapshot, frame, ID, mã lỗi)` tính một lần trong tổng; nhiều luật cùng mã không làm tăng số lỗi duy nhất. Phần việc không có dòng audit vẫn được chạy để không bỏ cờ khỏi mẫu số precision. Mẫu số 0 được giữ `null`.

L3 T và K1 có ID khác nhau sau khi xuất ở task khác: audit Hương đã ghi ID T cho lượt 2 và ID task K1 trong ghi chú; audit Hùng dùng ID K1 cho lượt 3. Phép đo dùng ID đúng phiên bản, không tự suy đoán ghép ID.

Manifest ghi hash của nguồn lưu trong Git. Đã đối chiếu dữ liệu chạy với nguồn sau khi chuẩn hóa khác biệt CRLF/LF do checkout Windows.

## 4. Kết quả theo mã và theo luật

| Mã | Lỗi audit đo được | Cờ | Khớp | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | --- | --- |
| E1 | 1 | 0 | 0 | 0/1 = 0,00% | null |
| E2 | 2 | 22 | 0 | 0/2 = 0,00% | 0/22 = 0,00% |
| E3 | 5 | 6 | 0 | 0/5 = 0,00% | 0/6 = 0,00% |
| E6 | 7 | 4 | 0 | 0/7 = 0,00% | 0/4 = 0,00% |
| E7 | 4 | 0 | 0 | 0/4 = 0,00% | null |
| E8 | 14 | 129 | 10 | 10/14 = 71,43% | 10/129 = 7,75% |
| **Tổng** | **33** | **161** | **10** | **10/33 = 30,30%** | **10/161 = 6,21%** |

| Luật | Cờ | Khớp audit | Precision tối thiểu |
| --- | ---: | ---: | --- |
| R_PTS | 4 | 0 | 0/4 = 0,00% |
| R_DUP | 0 | 0 | null |
| R_DAY | 22 | 0 | 0/22 = 0,00% |
| R_SIZE | 6 | 0 | 0/6 = 0,00% |
| R_CENTER | 0 | 0 | null |
| R_YAW | 0 | 0 | null |
| R_OCCLUDED | 129 | 10 | 10/129 = 7,75% |

R_OCCLUDED là luật khớp audit nhiều nhất: 10/129 cờ của luật có audit tương ứng, khoảng 7,75%. Luật bắt 7 ca L1 và 3 ca L3. Không bắt một ca E8 L1, hai ca bật occluded sai cần tắt ở L3 và một ca tắt sai còn lại ở L3.

Các luật E1/E2/E3/E6/E7 chưa có ca khớp trong audit hiện có. Những điều kiện về độ phủ, mặt đường và độ ổn định làm luật bỏ qua nhiều ca. Ca E1 đảo đầu có thể giữ nguyên trục PCA; hộp ma cũng có thể chứa điểm nền/cây. Không diễn giải 0 khớp thành bằng chứng mọi cờ đều nhầm. Cần kiểm thêm các cờ không có audit trước khi thay ngưỡng; ghi rõ phiên bản mã khi đo lại.

## 5. Ví dụ kiểm chứng

Ba ví dụ khớp audit thật được ghi trong qc_examples.csv: L1 K1, s01f45 #4737, #4744 và #4761, đều E8/R_OCCLUDED. Snapshot K1 có occluded=0, audit Trại ghi sửa và K2 có occluded=1. Chúng được tính theo audit, chưa phải xác nhận Gold.

Với các luật mới chưa có ca khớp audit, dùng riêng cảnh tự tạo; không cộng các ca dưới đây vào số đo VF:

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

Chạy từ gốc repo, dùng đúng dữ liệu VF và 10 snapshot trong nhánh này. Máy đã chạy bằng Python 3.13, NumPy 2.5.2, Matplotlib 3.11.2.

```powershell
$env:PYTHONUTF8 = "1"
$env:QC_PROFILE = "conservative"
py -3.13 -X utf8 scripts/script_eval.py ket-qua/checks.py ket-qua/measurement_inputs/r1/audit_log_r1_trial.csv --snapshots ket-qua/snapshots --schedule ket-qua/schedule.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --round 1 --flags-out ket-qua/flags_eval_r1.csv --out local/script_eval_r1_recheck.json
```

Lệnh trên ghi JSON kiểm lại vào local để không ghi đè các trường nguồn/hash đã bổ sung trong báo cáo JSON. So sánh số đếm 33 lỗi đối chiếu được, 10 khớp, 161 cờ và các bảng theo mã/luật.

Kiểm cổng QC trên snapshot vừa xuất trước bàn giao:

```powershell
py -3.13 -X utf8 ket-qua/checks.py ket-qua/snapshots/r1_L3_T.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --out local/flags_L3_T.csv
```

Mở một cờ trên đúng snapshot được ghi trong CSV:

```powershell
py -3.13 -X utf8 scripts/bev_viz.py ket-qua/flags_eval_r1.csv --snapshot ket-qua/snapshots/r1_L1_K1.csv --data-vf "D:\VinUni-AI in Action\Lab14\Data-VF" --checks ket-qua/checks.py --out local/qc_review/L1_K1
```

Ảnh VF/BEV chỉ dùng cục bộ, không thuộc hồ sơ công khai. Khi không đủ bằng chứng, ghi ca chờ xác minh thay vì tự chốt lỗi/cờ nhầm.

## 7. Kiểm thử và phạm vi bàn giao

Đã chạy **23/23 kiểm thử đạt**, gồm 15 kiểm thử có sẵn và 8 kiểm thử mới cho đúng bản 7 luật:

```powershell
$env:PYTHONUTF8 = "1"
py -3.13 -X utf8 -m unittest discover -s tests -v
```

Đã kiểm CSV đủ cột, frame/ID khớp snapshot đầu vào, số cờ/khớp khớp JSON và mã nguồn checks.py không đổi so với main. Code và báo cáo có hỗ trợ Codex; kết quả được kiểm lại bằng công cụ lab, cảnh tự tạo và dữ liệu thật. Các ví dụ tự tạo được tách khỏi chỉ số VF.

Hồ sơ này bàn giao **vòng 1** để nhóm review. Chưa có kết quả vòng 2; không dùng số vòng 1 để giả lập cải thiện. Sau khi nhóm duyệt guideline v1 và lịch đổi vai, Trại làm T tại L3, K1 tại L1 và K2 tại L2, chạy QC trước bàn giao và đo lại bằng cùng cách đối chiếu.

Đề xuất mục tiêu cá nhân dựa trên audit Hương: L3 T có 6 E8 trên 62 hộp trong 50 m (9,68%); giảm ít nhất 50% tỷ lệ này ở vòng 2, rà cả thuộc tính bật sai và tắt sai. Nhóm chốt mục tiêu trước vòng 2. Nếu Coach đổi phạm vi sang 30 m, phải tính lại cả hai mốc trên cùng phạm vi. K1 đổi người kiểm nên báo cáo trước/sau cần ghi rõ.
