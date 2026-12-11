<h1 align="center">Day 24 · Dây chuyền cuboid</h1>

<p align="center">
  <a href="docs/lab/nhap-mon-day-24.html"><img src="docs/assets/nhap-mon/hoi-an.jpg" alt="Phố Hội An, hai người đi cạnh xe đạp. Bấm để mở bài tập đọc ảnh." width="720"></a>
</p>

<p align="center"><a href="docs/assets/nhap-mon/NGUON-ANH.md">Ảnh Hội An · Mark Fischer · CC BY-SA 2.0</a></p>

<p align="center">
  <img alt="Bài nhập môn bằng ảnh" src="https://img.shields.io/badge/Nh%E1%BA%ADp%20m%C3%B4n-25%E2%80%9335%20ph%C3%BAt-2e548a?style=flat-square">
  <img alt="CVAT 3D" src="https://img.shields.io/badge/CVAT-3D-1a3355?style=flat-square">
  <img alt="240 phút" src="https://img.shields.io/badge/Bu%E1%BB%95i-240%20ph%C3%BAt-2f8f5b?style=flat-square">
  <img alt="Có bài làm cá nhân" src="https://img.shields.io/badge/Th%E1%BB%B1c%20h%C3%A0nh-C%C3%A1%20nh%C3%A2n%20%7C%20Nh%C3%B3m-667085?style=flat-square">
</p>

<h3 align="center">Ba người đã kiểm một lô nhãn.<br><em>Bạn cần bằng chứng gì trước khi ký giao lô?</em></h3>

---

## Bắt đầu ở đây

Sau khi clone, mở các tệp HTML bằng trình duyệt từ thư mục `docs/` trên máy. Ví dụ, mở `docs/lab/nhap-mon-day-24.html` để làm bài cá nhân hoặc `docs/qc5.html` để tính quyết định QC5.

| Bạn muốn làm gì? | Mở gì trước? | Bạn làm ra gì? |
| --- | --- | --- |
| **Làm một mình hoặc mới học** | [Bài tập bằng ảnh thật](docs/lab/nhap-mon-day-24.html) · 25–35 phút, dùng trình duyệt hoặc giấy | Chọn nhãn, ghi dấu hiệu, quyết định ba lô và tự kiểm lại |
| **Làm thực hành CVAT theo nhóm** | [Hướng dẫn lab](docs/lab-day24.html) · [Lệnh thực hành](ngay-24/lab-24.md) · [Tự kiểm từng chặng](CHECKPOINTS.md) | Sửa nhãn 3D qua hai lượt kiểm, chạy luật và nghiệm thu cả lô |

**Làm nhóm mà chưa quen code?** Bạn có thể bắt đầu ở phần kiểm bằng mắt hoặc ghi bằng chứng vào nhật ký. Khi nhóm thử script, lấy các ca bạn đã kiểm để xem công cụ bắt đúng hay báo nhầm.

**Thử ngay trên ảnh đầu trang.** Bạn sẽ gán nhãn gì cho người áo tím đang cầm tay lái? Nhìn vị trí chân và tư thế rồi mở [bài bằng ảnh thật](docs/lab/nhap-mon-day-24.html#hoi-an) để tự đối chiếu.

Ngày 13 bạn đã căn cuboid. Ngày 14 bạn dùng PointPillars để tạo nhãn gợi ý. Hôm nay, cả nhóm sửa các nhãn đó, chuyền qua hai người kiểm và ghi lại vì sao từng hộp được giữ, sửa, thêm hoặc xóa. Cuối buổi, nhóm ký một quyết định cho cả lô: **Release** để giao, **Hold** để chờ kiểm thêm hoặc **Rework** để sửa rồi kiểm lại.

**Sau buổi này, bạn làm được:**

- Căn tâm, đáy, kích thước và hướng đầu của cuboid bằng camera và các góc nhìn LiDAR.
- Chuyền một phần việc từ tác giả qua K1 và K2, xuất snapshot sau từng lượt và ghi bằng chứng vào audit.
- Viết luật gắn cờ, đọc precision/recall và giải thích cờ nhầm hoặc lỗi bỏ sót.
- Dùng Phiếu QC 5 để kiểm cả hộp đã có và frame có thể còn thiếu vật.

## Ba hình đúng/sai · Thử nhìn trước khi mở lời giải

Dùng [ảnh bãi xe thật](docs/assets/nhap-mon/bai-xe.jpg) để tìm đèn hậu, mặt đường và phần thân xe bị che. [Bài nhập môn đặt ảnh cạnh cả ba sơ đồ](docs/lab/nhap-mon-day-24.html#anh-xe).

**Thử trên CVAT:** Trỏ chuột vào dòng **Car** trong bảng **Objects** để hiện chấm điều khiển. Vòng vàng trong ảnh chỉ vị trí bắt đầu kéo. Cả ba ảnh chụp dùng [cảnh điểm minh họa tự tạo](docs/assets/nhap-mon/NGUON-ANH.md#ảnh-chụp-cvat).

### A · Hộp quay ngược đầu

![Hai hộp cùng vị trí và kích thước. Bên đúng chỉ đầu xe, bên sai chỉ đuôi.](docs/assets/nhap-mon/huong-hop.png)

![Ảnh CVAT Top. Vòng số 1 bao quanh chấm xanh nằm ngoài hộp, ngay phía trên cạnh dài.](docs/assets/cvat-demo/top-xoay.png)

**1 · Xoay ở Top (góc trên).** Nhấn giữ **chấm xanh** phía ngoài hộp rồi kéo theo cung quanh tâm. So lại mũi tên hướng đầu xe với camera.

**Thử nhìn:** Dấu hiệu nào cho biết mũi tên đang chỉ về đuôi?

<details>
<summary>Mở lời giải · Hướng đầu xe</summary>

Đèn hậu giúp nhận ra đuôi xe. Nếu tâm và kích thước còn khớp, chỉ chỉnh hướng đầu hộp sau khi kiểm camera.

</details>

### B · Hộp lơ lửng

![Góc nhìn bên. Hộp đúng chạm mặt đường. Hộp sai có khoảng hở dưới đáy.](docs/assets/nhap-mon/day-hop.png)

![Ảnh CVAT Side. Vòng số 2 nằm trong lòng hộp, cách các chấm đỏ ở góc.](docs/assets/cvat-demo/side-ha.png)

**2 · Hạ ở Side (góc bên).** Nhấn giữ **trong lòng hộp**, tránh các chấm góc, rồi kéo thẳng xuống. Dừng khi đáy chạm hàng điểm nền. Cách này giữ nguyên chiều cao hộp.

**Thử nhìn:** Hạ cả hộp hay chỉ kéo cạnh đáy?

<details>
<summary>Mở lời giải · Đáy hộp</summary>

Hạ cả hộp. Kéo riêng cạnh đáy làm thay đổi chiều cao của khung.

</details>

### C · Hộp quá nhỏ hay lệch tâm?

![Cùng một thân xe với hộp đúng, hộp co nhỏ quanh cùng tâm và hộp giữ kích thước nhưng bị lệch tâm.](docs/assets/nhap-mon/kich-thuoc-va-tam.png)

![Ảnh CVAT Front. Vòng số 3 bao quanh chấm đỏ ở góc trên bên phải của hộp.](docs/assets/cvat-demo/front-noi.png)

**3 · Nới ở Front (góc trước).** Nhấn giữ **chấm đỏ ở góc trên bên phải** rồi kéo ngang ra ngoài để nới chiều rộng. Mép đối diện giữ nguyên nên tâm hộp sẽ dịch theo. Kiểm lại cả hai mép trước khi lưu.

**Thử nhìn:** Hộp nào cần nới cạnh? Hộp nào cần dời nguyên khung?

<details>
<summary>Mở lời giải · Kích thước và tâm</summary>

Khung giữa cắt thân xe dù tâm đúng, nên nới cạnh. Khung phải giữ kích thước nhưng sai vị trí, nên dời cả hộp.

</details>

## Chuẩn bị nếu làm thực hành CVAT

1. Một thành viên fork repo Student gốc, để fork **Public** và đặt tên theo [mẫu trong SUBMISSION](SUBMISSION.md#tên-fork-và-cách-nộp). Mời các thành viên làm collaborator. Mỗi người clone từ URL của fork nhóm rồi mở terminal trong thư mục repo. Dùng Python 3.11 trở lên.
2. Bật CVAT local đã cài ở Day 12–13. Mở trang [thông tin phiên bản CVAT local](http://localhost:8080/api/server/about) và đọc trường `version`. Đổi cổng nếu CVAT của bạn dùng cổng khác. Lab hỗ trợ CVAT nhánh 2.x từ 2.83. Cài SDK có cùng hai số đầu với CVAT. Ví dụ máy chạy CVAT 2.83.0 thì dùng:

   ```sh
   python -m pip install -r requirements.txt "cvat-sdk==2.83.0"
   python -c "from importlib.metadata import version; print(version('cvat-sdk'))"
   ```

   Nếu CVAT dùng bản khác, thay `2.83.0` bằng phiên bản SDK tương ứng. Khi PyPI thiếu đúng bản vá, chọn SDK cùng nhánh, ví dụ `"cvat-sdk==2.83.*"` cho CVAT 2.83.x. Nếu CVAT cũ hơn 2.83, cập nhật CVAT local trước khi làm bài. [Tương thích giữa CVAT và SDK](https://docs.cvat.ai/docs/api_sdk/#component-compatibility)

   Giải nén ZIP Data-VF của Coach vào `data/` hoặc ra ngoài repo. Dùng cùng môi trường Python để kiểm dữ liệu và kết nối trước khi chia task.

   ```sh
   python check_setup.py --cvat-url http://localhost:8080 --cvat-user TEN_DANG_NHAP --data-vf "DUONG_DAN_DATA_VF"
   ```

   Nhập mật khẩu CVAT local khi được hỏi. Lệnh so phiên bản CVAT và SDK, đăng nhập rồi thử đọc danh sách task. Nếu API task chưa sẵn sàng, đợi CVAT khởi động xong và chạy lại. Khi thấy **Sẵn sàng**, dùng [lệnh chia lượt](ngay-24/lab-24.md#t1t3--chia-lượt-và-xuất-snapshot) để lấy danh sách frame trước khi tạo task.
3. Mở task CVAT đã chuẩn bị trên máy tác giả hoặc [tạo task 3D từ BIN](ngay-24/lab-24.md#tạo-task-cvat-3d). Kiểm đúng sáu frame được giao và thử mở ảnh camera trước khi nạp pre-label. Điền [TEAM](TEAM.md). Với mỗi phần việc, ghi rõ ai gán nhãn, ai kiểm lần 1 và ai kiểm lần 2. Mở [đồng hồ Day 24](docs/lab/timer-lab-24.html) nếu nhóm tự canh giờ.

## Lịch buổi thực hành CVAT · 240 phút

```mermaid
flowchart LR
    T1["14:00 · Chia vai và tạo pre-label"] --> T3["14:45 · Kiểm chéo vòng 1"]
    T3 --> T4["15:30 · Viết luật"]
    T4 --> T6["16:30 · Kiểm chéo vòng 2"]
    T6 --> T7["17:10 · Nghiệm thu"]
    T7 --> T9["17:35 · Trình bày"]
```

| Giờ | Chặng | Nhóm cần có khi xong |
| --- | --- | --- |
| 14:00–14:45 | T1–T2 · Chia vai, guideline v0, pre-label | Lịch chuyền và snapshot gốc r0 cho từng phần việc |
| 14:45–15:30 | T3 · Tác giả → K1 → K2 | Ba snapshot mỗi phần việc, nhật ký vòng 1 |
| 15:30–16:30 | T4–T5 · Viết luật, tìm điểm yếu, duyệt thay đổi | `checks.py`, báo cáo script, guideline v1 |
| 16:30–17:10 | T6 · Vòng 2 có cổng QC | Snapshot T/K1/K2 từng phần việc và nhật ký vòng 2 |
| 17:10–17:35 | T7–T8 · Nghiệm thu, đối chiếu gold do coach mở | Hai CSV QC, quyết định lô, nhận xét có số |
| 17:35–18:00 | T9 · Trình bày và exit ticket | `present.pdf` đủ 5 slide, mỗi người làm exit ticket 3 câu |

## Làm lab · Mở đúng công cụ ở từng chặng

| Khi cần | Dùng |
| --- | --- |
| Chia lượt và xuất snapshot CVAT | [Trang chia phần việc](docs/lab/phan-chia-cong-viec.html), `python scripts/data_vf_schedule.py Data-VF --members T1 T2 T3 T4 --seed 24`, [lệnh T1–T3](ngay-24/lab-24.md#t1t3--chia-lượt-và-xuất-snapshot), [mẫu audit vòng 1](templates/audit_log_r1.csv) |
| Viết thêm luật và xem audit | [Lệnh T4–T6](ngay-24/lab-24.md#t4t6--sprint-và-cổng-qc), [starter ba luật](scripts/checks_starter.py), [mẫu audit vòng 2](templates/audit_log_r2.csv) |
| Quyết định có giao lô | [Phiếu QC 5](docs/qc5.html), [mẫu kiểm cuboid](docs/qc5.csv), [mẫu quét frame](docs/qc5-frames.csv) |
| Soát đủ tệp trước khi nộp | `python -m labkit`; dùng `--checkpoint round-1` hoặc `--checkpoint qc` nếu đang giữa buổi |

> [!IMPORTANT]
> T7 lấy mẫu ít nhất 60 cuboid trong 50 m của **cả nhóm**, theo hạn ngạch từng phần việc, frame bẫy và lớp/khoảng cách nếu có. Quét thêm frame để tìm vật chưa có hộp. Một E5 nặng đã xác minh trong lượt quét dẫn đến **Rework** dù các hộp trong mẫu đạt. Nếu bằng chứng còn thiếu, ghi ca chờ phân xử. Xem [quy định làm bài](RULES.md) và [luật quyết định đầy đủ](docs/lab-day24.html#khuon-qc5).

## Chấm điểm và nộp bài

Bài bằng ảnh dùng phiếu tự kiểm để tự luyện. [Rubric](RUBRIC.md) mô tả thang điểm 100 của bài thực hành, gồm hồ sơ nhóm và exit ticket cá nhân.

Cuối buổi, mở [mục 12 của hướng dẫn lab](docs/lab-day24.html#exit) trong trình duyệt từ thư mục đã clone. Exit ticket gồm 3 câu trắc nghiệm, tối đa 7 điểm. Coach phát và thu bài của từng người.

Trước khi nộp, chạy `python -m labkit --checkpoint submit` và đối chiếu [danh sách tệp phải nộp](SUBMISSION.md). Commit hồ sơ trong `ket-qua/` lên fork của nhóm, rồi mỗi thành viên nộp link fork lên LMS. Không commit dữ liệu trong file zip của coach (BIN/PCD, ảnh camera) và ảnh BEV dựng từ dữ liệu đó.

## Bản đồ repo

| Vị trí | Nội dung |
| --- | --- |
| [`docs/`](docs/) | Hướng dẫn HTML, đồng hồ và Phiếu QC 5 |
| [`ngay-24/`](ngay-24/) | Sổ tay lệnh theo chặng |
| [`scripts/`](scripts/) | Lịch chuyền, xuất snapshot, starter kiểm hộp và báo cáo audit |
| [`templates/`](templates/) | Mẫu nhật ký và đề xuất đổi guideline |
| [`ket-qua/`](ket-qua/) | Hồ sơ làm bài, commit lên fork để nộp |

## Góp ý bài lab L2 (30 giây)

[Mở form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform).
