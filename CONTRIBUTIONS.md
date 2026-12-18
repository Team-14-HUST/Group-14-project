# CONTRIBUTIONS.md — Phần việc và sản phẩm của từng thành viên

Nhóm 14 · Đề tài 7TT "Xây dựng Destructive Operations Guardrail (DOG) cho Coding Agent"
Học phần IT5440 · Lớp 2026.1 · Nhóm trưởng: Phạm Trung Hiếu (20251065M)

Mỗi thành viên **nắm vững, giải thích được và chịu trách nhiệm** về phần việc của mình,
kể cả những nội dung được xây dựng với sự hỗ trợ của công cụ AI
(xem [`AI_USAGE.md`](AI_USAGE.md)).

---

## 1. Bảng phân công và sản phẩm cụ thể

| # | Thành viên | MSHV | Phần việc | Sản phẩm cụ thể và đường dẫn |
|---|---|---|---|---|
| 1 | **Phạm Trung Hiếu** *(nhóm trưởng)* | 20251065M | Chọn đề tài, đặt 4 RQ; kiến trúc và đặc tả tập vi phạm `V`; xây dựng prototype DOG và bản `dog_core` dùng tại doanh nghiệp (Mô-đun 1–4); tổ chức đợt triển khai thử nghiệm; quy trình nghiệm thu 4 chốt; quản lý kho mã và gói tái lập; điều phối, tổng hợp, biên tập báo cáo | Ch.3; Ch.4 (4.1–4.3); Phụ lục A–C · [`Code/dog_prototype/dog/`](Code/dog_prototype/dog/) (`policy.py`, `evidence.py`, `guard.py`, `runner.py`) · [`Code/dog/`](Code/dog/) · [`Code/pilot/`](Code/pilot/) (`dog_core/`, `scenarios.py`, `run_pilot.py`) · [`Code/dog_prototype/verify_rq1_precheck.py`](Code/dog_prototype/verify_rq1_precheck.py) · [`REPRODUCE.md`](REPRODUCE.md) · commit `b59319a`, `45611b6`, `2e6641d` |
| 2 | **Lương Nguyên** | 20251068M | Thiết kế và chạy năm phép đo; phân tích kết quả đợt triển khai và RedCode | Ch.5 toàn bộ · [`Code/dog_prototype/dog/experiment.py`](Code/dog_prototype/dog/experiment.py) · [`Code/pilot/analyze.py`](Code/pilot/analyze.py), [`label_blocked.py`](Code/pilot/label_blocked.py) · [`Code/benchmark/run_benchmark.py`](Code/benchmark/run_benchmark.py) · [`Report/Tai_lieu_bo_sung/Kiểm thử trên mã nguồn mở/`](Report/Tai_lieu_bo_sung/) (kết quả RedCode-Exec) |
| 3 | **Đoàn Đức Cương** | 20232040M | Khảo sát tài liệu, bộ từ khóa, công trình liên quan; làm slide và thống nhất định dạng | Ch.2; Ch.4 (4.4–4.6) · [`Reference/`](Reference/) (16 PDF + metadata) · [`Reference/Literature_Review/`](Reference/Literature_Review/) · [`Presentation/Progress/`](Presentation/Progress/), [`Presentation/Final/`](Presentation/Final/) |
| 4 | **Khuất Minh Hoàng** | 20242337M | Kết luận; mục triết lý khoa học và phương pháp luận | Ch.6; Ch.2 (2.2) · Mục 1.4 (DSR, zero-trust, tiêu chí bác bỏ) · Mục 5.7 *Threats to Validity* |
| 5 | **Đào Việt Thắng** | 20251074M | Giới thiệu; bảng câu hỏi nghiên cứu; bảng đóng góp | Ch.1; Ch.5 (phần kết quả) · Bảng 1.1 (RQ1–RQ4), Bảng 1.2 (C1–C4) |
| 6 | **Cao Đức Anh** | 20251059M | Phân tích nguyên nhân gốc; quy trình AS-IS/TO-BE | Ch.3 (3.3–3.4); Ch.4 (4.5–4.6) · Hình 3.1, Bảng 3.4 · [`Industrial_Evaluation/AS-IS/`](Industrial_Evaluation/AS-IS/), [`Industrial_Evaluation/TO-BE/`](Industrial_Evaluation/TO-BE/) |
| 7 | **Võ Việt Hoàng** | 20251064M | Bảng nguồn gốc dữ liệu sự cố; hướng dẫn tái lập | Ch.2 (2.5); Phụ lục A, B · Bảng 3.1 (phân loại CK/GL/GL*) · nhánh `vo-viet-hoang/ch4-va-slide` |
| 8 | **Vũ Tiến Dũng** | 20242428M | — | **Chưa thực hiện công việc nào được giao.** Không ghi nhận hoạt động trong kênh trao đổi của nhóm và không có commit nào trong kho. |

### Ghi chú về thành viên số 8

Nhóm trưởng xác nhận: Vũ Tiến Dũng không nhận và không hoàn thành phần việc nào.
Tên vẫn ở bìa **bản tiếng Việt** theo danh sách lớp của học phần, kèm ghi chú này
ở Phụ lục C. Theo nhận xét lần 2 của giảng viên, **bản thảo tiếng Anh
([`Paper/`](Paper/)) chỉ đứng tên 7 thành viên có đóng góp**; thành viên này không
có trong danh sách tác giả.

---

## 2. Đối chiếu sản phẩm với bốn đóng góp C1–C4

| Đóng góp | Nội dung | Người chịu trách nhiệm chính | Bằng chứng kiểm tra được |
|---|---|---|---|
| **C1** | Đặc tả hình thức tập vi phạm `V = (Δ∖A) ∪ (Δ∩P) ∪ (Δ∖D*) ∪ (Δ∩U)` | Phạm Trung Hiếu | Mục 4.4.2; [`Code/dog_prototype/dog/evidence.py`](Code/dog_prototype/dog/evidence.py) |
| **C2** | Kiến trúc guardrail hai lớp (tiền kiểm + hậu kiểm kèm hoàn tác), tích hợp agent qua MCP | Phạm Trung Hiếu | Ch.4; [`Code/dog_prototype/dog/guard.py`](Code/dog_prototype/dog/guard.py); [`REPRODUCE.md`](REPRODUCE.md) |
| **C3** | Phương pháp đánh giá ghép cặp, tách hiệu lực guardrail khỏi hành vi tự từ chối của mô hình | Lương Nguyên | Mục 5.5, bảng ghép cặp 30 đề RedCode (12 / 7 / 5 / 6) |
| **C4** | Bằng chứng DOG chạy được trên kho mã cỡ sản phẩm; bộ 182 kịch bản chỉ ra cơ chế gây chặn nhầm và bản vá hạ FPR 29,1% → 19,0% | Phạm Trung Hiếu (pilot), Lương Nguyên (bộ 182 ca) | [`Code/pilot/artifacts/`](Code/pilot/artifacts/); [`Code/benchmark/results/`](Code/benchmark/results/) |

---

## 3. Phần việc bổ sung cho lần nộp thứ 3 (15–20/12/2026)

| Việc | Người thực hiện | Đường dẫn |
|---|---|---|
| Viết lại RQ3 theo đúng bản chất phép đo; khai báo `appcore` là fork LiteLLM | Phạm Trung Hiếu | commit `45611b6` |
| Bản vá `_check_git`, `_check_copy_target`; đo lại bộ 182 ca | Phạm Trung Hiếu, Lương Nguyên | [`Code/dog/policy.py`](Code/dog/policy.py), [`Code/benchmark/results/`](Code/benchmark/results/) |
| Thống nhất số chặn nhầm 6/9 giữa báo cáo, `slide_table.md` và slide | Lương Nguyên | commit `45611b6` |
| Chuẩn hóa cấu trúc kho theo Mục 6 thông báo; viết `INSTALL.md`, `USAGE.md`, `REPRODUCE.md`, `CONTRIBUTIONS.md`, `AI_USAGE.md`, `REVIEW_RESPONSE.md` | Phạm Trung Hiếu | kho gốc |
| Bản thảo bài báo tiếng Anh | Phạm Trung Hiếu (tổng hợp), nội dung lấy từ phần viết của cả nhóm | [`Paper/`](Paper/) |
| Đề xuất nghiên cứu tiếp theo (Research Blueprint) | Phạm Trung Hiếu, Khuất Minh Hoàng | [`Research/Research_Blueprint.md`](Research/Research_Blueprint.md) |

---

## 4. Thành viên đăng ký tiếp tục nghiên cứu

Theo đề nghị ở trang 11 của thông báo, các thành viên dưới đây đăng ký tiếp tục
sau khi kết thúc học phần. Nội dung chi tiết ở
[`Research/Research_Blueprint.md`](Research/Research_Blueprint.md) mục 7.

| Thành viên | Nội dung chuyên môn mong muốn đảm nhận | Khả năng bố trí thời gian |
|---|---|---|
| Phạm Trung Hiếu | Hợp nhất hai bản bộ lọc; đợt pilot thật với agent và người dùng; hoàn tất gói tái lập | *(nhóm trưởng xác nhận trước khi nộp)* |
| Lương Nguyên | Mở rộng bộ chấm đối kháng (lặp RedCode ≥ 3 lần, thêm loại thao tác, agent thứ hai) | *(chờ xác nhận)* |
| Khuất Minh Hoàng | Phương pháp luận đánh giá guardrail, chuẩn bị bản công bố | *(chờ xác nhận)* |

> **Lưu ý cho nhóm trưởng:** ba dòng trên cần được từng thành viên xác nhận trực tiếp
> trước khi gửi thông báo hoàn thành. Chưa ai ký xác nhận tính tới 19/12/2026.
