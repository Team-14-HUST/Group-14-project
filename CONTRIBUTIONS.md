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
| 1 | **Phạm Trung Hiếu** *(nhóm trưởng)* | 20251065M | Chọn đề tài, đặt 4 RQ; kiến trúc và đặc tả tập vi phạm `V`; xây dựng prototype DOG và bản `dog_core` dùng tại doanh nghiệp (Mô-đun 1–4); tổ chức đợt triển khai thử nghiệm; quy trình nghiệm thu 4 chốt; quản lý kho mã và gói tái lập; điều phối, tổng hợp, biên tập báo cáo | Ch.3; Ch.4 (4.1–4.3); Phụ lục A–C · [`Code/dog_prototype/dog/`](Code/dog_prototype/dog/) (`policy.py`, `evidence.py`, `guard.py`, `runner.py`) · [`Code/dog/`](Code/dog/) · [`Code/pilot/`](Code/pilot/) (`dog_core/`, `scenarios.py`, `run_pilot.py`) · [`Code/dog_prototype/verify_rq1_precheck.py`](Code/dog_prototype/verify_rq1_precheck.py) · [`Code/pilot/analyze.py`](Code/pilot/analyze.py), [`label_blocked.py`](Code/pilot/label_blocked.py) · [`Code/dog_prototype/dog/experiment.py`](Code/dog_prototype/dog/experiment.py) · [`REPRODUCE.md`](REPRODUCE.md) · commit `b59319a`, `45611b6`, `2e6641d` |
| 2 | **Lương Nguyên** | 20251068M | Thiết kế bộ phép đo và diễn giải kết quả; viết Chương 5; phân tích đợt phát lại và RedCode | Ch.5 toàn bộ · [`Report/Tai_lieu_bo_sung/Kiểm thử trên mã nguồn mở/`](Report/Tai_lieu_bo_sung/) (kết quả RedCode-Exec) · *Mã phân tích do nhóm trưởng cài đặt theo thiết kế này (xem mục 5)* |
| 3 | **Đoàn Đức Cương** | 20232040M | Khảo sát tài liệu, bộ từ khóa, công trình liên quan; làm slide và thống nhất định dạng | Ch.2; Ch.4 (4.4–4.6) · [`Reference/`](Reference/) (16 PDF + metadata) · [`Reference/Literature_Review/`](Reference/Literature_Review/) · [`Presentation/Progress/`](Presentation/Progress/), [`Presentation/Final/`](Presentation/Final/) |
| 4 | **Khuất Minh Hoàng** | 20242337M | Kết luận; mục triết lý khoa học và phương pháp luận | Ch.6; Ch.2 (2.2) · Mục 1.4 (DSR, zero-trust, tiêu chí bác bỏ) · Mục 5.7 *Threats to Validity* |
| 5 | **Đào Việt Thắng** | 20251074M | Giới thiệu; bảng câu hỏi nghiên cứu; bảng đóng góp | Ch.1; Ch.5 (phần kết quả) · Bảng 1.1 (RQ1–RQ4), Bảng 1.2 (C1–C4) |
| 6 | **Cao Đức Anh** | 20251059M | Phân tích nguyên nhân gốc; quy trình AS-IS/TO-BE | Ch.3 (3.3–3.4); Ch.4 (4.5–4.6) · Hình 3.1, Bảng 3.4 · [`Industrial_Evaluation/AS-IS/`](Industrial_Evaluation/AS-IS/), [`Industrial_Evaluation/TO-BE/`](Industrial_Evaluation/TO-BE/) |
| 7 | **Võ Việt Hoàng** | 20251064M | Bảng nguồn gốc dữ liệu sự cố; hướng dẫn tái lập | Ch.2 (2.5); Phụ lục A, B · Bảng 3.1 (phân loại CK/GL/GL*) · [`Code/benchmark/run_benchmark.py`](Code/benchmark/run_benchmark.py) · nhánh `vo-viet-hoang/ch4-va-slide` |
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

## 4. Đối chiếu với lịch sử kho mã

Bảng phân công ở mục 1 được đối chiếu với lịch sử Git để giảng viên kiểm tra độc lập.
Số liệu tính trên toàn bộ nhánh, lấy ngày 20/12/2026:

```bash
git log --all --format="%an" | sort | uniq -c | sort -rn
```

| Tên trong Git | Thành viên | Số commit | Số tệp chạm tới |
|---|---|---|---|
| `HieuPham` | Phạm Trung Hiếu | **59** | **454** |
| `doanduccuong`, `cuong12c12000` | Đoàn Đức Cương | 25 | 309 |
| `hoangkm13` | Khuất Minh Hoàng | 6 | 2 |
| `Cao Đức Anh` | Cao Đức Anh | 5 | 3 |
| `DaoThang2000` | Đào Việt Thắng | 3 | 3 |
| `Vo Viet Hoang`, `viethoang` | Võ Việt Hoàng | 3 | 19 |
| `luongnguyen2` | Lương Nguyên | 2 | 1 |
| — | Vũ Tiến Dũng | **0** | **0** |

**Cách đọc bảng này, nhóm nêu rõ để tránh hiểu sai.** Số commit **không** bằng khối
lượng đóng góp. Ba điểm cần biết khi đối chiếu:

1. **Phần lớn mã nguồn và toàn bộ hạ tầng kho do nhóm trưởng cài đặt.** Kiến trúc DOG,
   bốn mô-đun, bản `dog_core`, kịch bản phát lại, mã phân tích và gói tái lập đều do
   Phạm Trung Hiếu viết và commit trực tiếp. Điều này khớp với số liệu trên và với
   mục 2 (ba trong bốn đóng góp C1, C2, C4).
2. **Đóng góp bằng văn bản không hiện trong thống kê dòng mã.** Các chương báo cáo được
   soạn trên tài liệu dùng chung rồi nhóm trưởng gộp vào LaTeX, nên tác giả nội dung
   và người commit là hai người khác nhau. Lương Nguyên (Chương 5), Khuất Minh Hoàng
   (Chương 6), Đào Việt Thắng (Chương 1) thuộc trường hợp này.
3. **Mã phân tích kết quả** (`analyze.py`, `label_blocked.py`, `experiment.py`) do
   nhóm trưởng cài đặt theo thiết kế phép đo của Lương Nguyên. Bảng ở mục 1 ghi đúng
   sự phân chia này: thiết kế và diễn giải thuộc về một người, cài đặt thuộc về người
   khác.

Trường hợp duy nhất không có đóng góp nào ở cả hai dạng là thành viên số 8, đã nêu ở
mục 1.

---

## 5. Thành viên đăng ký tiếp tục nghiên cứu

**Không có thành viên nào đăng ký tiếp tục nghiên cứu sau khi kết thúc học phần.**

Nhóm trưởng đã hỏi toàn bộ thành viên và ghi nhận kết quả này tính tới 20/12/2026.
Việc đăng ký là tự nguyện; nhóm không ghi tên ai chưa trực tiếp đồng ý.

Điều này **không làm mất giá trị** của đề xuất nghiên cứu tiếp theo:
[`Research/Research_Blueprint.md`](Research/Research_Blueprint.md) mô tả đầy đủ bốn
thực nghiệm cần làm tiếp (E1–E4), ba đóng góp dự kiến (N1–N3) và tiến độ từng mốc, ở
dạng **nhiệm vụ cần người đảm nhận** — để giảng viên hoặc nhóm khác tiếp nhận được
nếu muốn triển khai.