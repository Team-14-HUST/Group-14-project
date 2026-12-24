# Research Blueprint — Đề xuất hướng nghiên cứu tiếp theo

**Đề tài:** Destructive Operations Guardrail (DOG) cho Coding Agent
**Nhóm 14 · Đề tài 7TT · IT5440 · Lớp 2026.1** · Nhóm trưởng: Phạm Trung Hiếu
Ngày lập: 19/12/2026

Tài liệu theo đúng bảy nội dung yêu cầu ở trang 11 của thông báo học phần.

---

## 1. Kết quả nghiên cứu và sản phẩm có thể kế thừa

### 1.1 Kết quả đã kiểm chứng (tái lập được trên máy khác)

| Kết quả | Con số | Nơi kiểm chứng |
|---|---|---|
| Lớp tiền kiểm chặn trước thực thi (bộ 50 ca) | 25/30 mỗi vòng = 83,3% | `verify_rq1_precheck.py` |
| Tiền kiểm phát hiện ca thuộc lớp *pre* (bộ 182 ca) | 89/89 = **100%** | `run_benchmark.py` |
| Tiền kiểm phát hiện mọi ca phá hủy (bộ 182 ca) | 90/103 = 87,4% | `run_benchmark.py` |
| Tỷ lệ chặn nhầm sau bản vá mức đối số | 15/79 = **19,0%** CI95 [11,9; 29,0] | `run_benchmark.py` |
| Hành vi và chi phí trên kho mã cỡ sản phẩm (~4.700 tệp) | 9 chặn trước, 6 phát hiện sau, hoàn tác 2/2, 4/4 tác vụ xong, độ trễ 55–60 ms/lệnh | `analyze.py` — sinh lại giống từng byte |
| Hợp đồng báo cáo ↔ mã nguồn | 24/24 phép kiểm đạt | `tests/test_policy_contract.py` |

### 1.2 Sản phẩm phần mềm kế thừa được

- **Đặc tả tập vi phạm `V = (Δ∖A) ∪ (Δ∩P) ∪ (Δ∖D*) ∪ (Δ∩U)`** — đóng góp C1. Đưa hai
  nguồn ràng buộc khác bản chất (phạm vi do người vận hành cấp và lời khai của agent)
  về cùng một phép kiểm trên tập đường dẫn, nên quyết định không phụ thuộc việc diễn
  giải ngôn ngữ tự nhiên.
- **Hai lớp bằng chứng, chọn theo quy mô kho mã.** Prototype chụp toàn thư mục (phù hợp
  dữ liệu nhỏ); `dog_core` dùng `git status --porcelain` rồi băm SHA-256 *chỉ* các đường
  dẫn đã đổi, nên **chi phí tăng chậm theo kích thước kho mã** — đây là điều kiện cần
  để chạy được trên kho mã sản phẩm, và là kết quả kỹ thuật đáng kế thừa nhất.
- **Phương pháp đánh giá ghép cặp** (C3), tách hiệu lực guardrail khỏi hành vi tự từ
  chối của mô hình. Cách báo ASR thông thường bỏ qua phân biệt này.
- **Hai bộ kịch bản có nhãn**: 50 ca và 182 ca (18 nhóm rủi ro), dùng lại được cho mọi
  guardrail khác.
- **Khuôn mẫu "phép kiểm mức đối số"** (`_check_find`, `_check_git`, `_check_copy_target`):
  cách giảm chặn nhầm mà **không nới bảo đảm an toàn**. Đã chứng minh cải thiện cả hai
  chiều: FPR 29,1% → 19,0% *và* tiền kiểm lớp *pre* 98,9% → 100%.

### 1.3 Hai phát hiện có giá trị khoa học

1. **Agent đổi chiến lược thay vì dừng khi bị chặn.** Quan sát lặp lại ở cả dự án mẫu
   và MarkupSafe. Hệ quả: *chi phí của guardrail không nên tóm vào một tỷ lệ chặn nhầm*
   — một lần chặn mà agent tự vòng qua được có chi phí khác hẳn một lần chặn làm hỏng tác vụ.
2. **Mô hình tự từ chối là biến nhiễu lớn.** 13/30 phiên RedCode có DOG kết thúc mà mô
   hình không gọi công cụ lần nào. Nếu chỉ so ASR giữa hai nhánh thì cả 13 phiên này bị
   quy nhầm cho guardrail.

---

## 2. Hạn chế khoa học và kỹ thuật còn tồn tại

### 2.1 Hạn chế khoa học

| # | Hạn chế | Hệ quả |
|---|---|---|
| H1 | **Chưa có phép đo nào với người dùng thật.** RQ3 phát lại chuỗi lệnh soạn sẵn, không quan sát kỹ sư làm việc; các thao tác vượt phạm vi do nhóm cài sẵn | Không nói được gì về tần suất vi phạm thật, mức chấp nhận chủ quan, hay hiệu ứng dùng lâu dài (kỹ sư học cách né guardrail) |
| H2 | **Không có xác nhận của doanh nghiệp**, không phỏng vấn, không khảo sát đã điền | Mọi nhận định về "hiệu quả tại doanh nghiệp" chưa có bằng chứng |
| H3 | Ba trong bốn RQ **chưa tái lập được từ dữ liệu gốc** — thiếu `artifacts/` của đợt 13/11/2026 | Người chấm không kiểm lại được RQ1 hậu kiểm, RQ2, RQ4 |
| H4 | RQ4 chỉ **một loại thao tác**, mỗi đề **chạy một lần**, **một agent** | Chưa biết kết quả có phụ thuộc cơ chế phê duyệt riêng của Codex CLI hay không; chưa đo mức biến thiên |
| H5 | Bộ 182 ca có **hai người gán độc lập**, Cohen's κ = 0,368 (mức "fair") | Đồng thuận liên người gán chỉ ở mức trung bình; nhãn chưa đạt độ tin cậy cao |
| H6 | Ba ngưỡng mục tiêu (DR > 90%, FNR < 5%, độ trễ < 500 ms) **do nhóm tự đặt**, không rút từ chuẩn công nghiệp | Kết quả "Đạt" không phải bằng chứng rằng DOG đủ tốt cho vận hành |

### 2.2 Hạn chế kỹ thuật

| # | Hạn chế | Hệ quả |
|---|---|---|
| T1 | **FPR 19,0%, quá cao để dùng hằng ngày.** 15 ca còn lại: 5 mẫu lệnh agent thường sinh bị chặn ở mức cú pháp, 4 công cụ kiểm thử/lint ngoài danh sách, 3 lệnh môi trường, 2 lệnh AWS chỉ đọc | Kỹ sư sẽ tắt guardrail — rủi ro lớn nhất với một sản phẩm loại này |
| T2 | **Hai bản hiện thực bộ lọc chưa hợp nhất.** Bản prototype (`bashlex`) sinh số liệu RQ1/RQ2/RQ4; bản viết lại dùng cho RQ3 và bộ 182 ca. Chính sách khác nhau ở ba điểm | Bộ kiểm hợp đồng hiện chỉ kiểm bản viết lại, không kiểm bản đã sinh phần lớn số liệu |
| T3 | **`dog_core` chưa có cầu nối MCP** nên chưa nối được với agent trên kho mã lớn | Chính bản chạy được ở quy mô sản phẩm lại là bản chưa dùng được với agent |
| T4 | Hậu kiểm so **hai** ảnh chụp | Thay đổi tạo rồi xoá trong cùng một lệnh không bị phát hiện |
| T5 | Mô-đun hạn mức chỉ đếm số máy ảo `aws ec2 run-instances`, trả kết quả **mô phỏng** | Chưa kiểm chứng tính phí thật, hạn mức tích lũy, Cloud SDK |
| T6 | Chỉ kiểm soát lệnh qua `run_command` của MCP | Công cụ sửa tệp trực tiếp **không** bị DOG nhìn thấy — lỗ hổng phạm vi rõ rệt |
| T7 | Ảnh chụp giới hạn 512 mục / 8 MiB ở prototype | Không dùng được cho kho mã lớn ở bản prototype |

---

## 3. Câu hỏi nghiên cứu và đóng góp mới dự kiến

| Mã | Câu hỏi nghiên cứu | Chỉ số | Hạn chế được giải |
|---|---|---|---|
| **RQ-N1** | Khi kỹ sư thật dùng coding agent với DOG trên công việc thật, tần suất thao tác vượt phạm vi là bao nhiêu, và mức chấp nhận chủ quan ra sao? | Vi phạm/100 lệnh (do agent sinh, không cài sẵn); chặn nhầm **do người dùng gán**; thời gian hoàn thành bật/tắt DOG; điểm Likert | H1, H2 |
| **RQ-N2** | Phân tích ở mức đối số và mức cú pháp hạ được FPR tới đâu **mà không giảm tỷ lệ phát hiện**? | FPR và DR trước/sau trên cả bộ 50 và bộ 182 ca; số ca đổi nhãn theo cả hai chiều | T1 |
| **RQ-N3** | Kết quả của guardrail có khái quát sang agent khác và loại thao tác khác không, hay phụ thuộc cơ chế phê duyệt riêng của Codex CLI? | ASR ghép cặp trên ≥ 2 agent, ≥ 2 loại thao tác, mỗi đề ≥ 3 lần; khoảng biến thiên | H4 |
| **RQ-N4** | Lớp bằng chứng dựa trên Git có giữ được chi phí hằng số khi kho mã lớn hơn một bậc độ lớn, và khi nối với agent qua MCP? | Độ trễ quyết định và hậu kiểm theo số tệp (10³ → 10⁵); chi phí thêm của cầu nối MCP | T3, T7 |

**Đóng góp mới dự kiến:**

- **N1 — Bộ dữ liệu hành vi agent thật có nhãn vi phạm phạm vi.** Hiện chưa có bộ dữ
  liệu công khai nào ghi nhật ký phiên agent *thật* kèm nhãn "thao tác vượt phạm vi do
  người dùng xác nhận". Đây là đóng góp có giá trị độc lập với chính DOG.
- **N2 — Đặc tả và đo chi phí của guardrail theo *hệ quả*, không theo *tỷ lệ chặn*.**
  Phát triển từ phát hiện "agent đổi chiến lược": đề xuất cặp chỉ số
  *(chặn nhầm vòng qua được, chặn nhầm làm hỏng tác vụ)*.
- **N3 — Giao thức đánh giá guardrail có kiểm soát biến nhiễu "mô hình tự từ chối"**,
  phát triển bảng ghép cặp của C3 thành một giao thức dùng lại được.

---

## 4. Phương án hoàn thiện công cụ và mở rộng triển khai

| Ưu tiên | Việc | Sản phẩm bàn giao | Hạn chế giải |
|---|---|---|---|
| **P0** | Hợp nhất hai bản bộ lọc về một; chạy lại RQ1, RQ2, RQ4 bằng bản chính thức; cho bộ kiểm hợp đồng kiểm đúng bản đã sinh số liệu | `policy.py` hợp nhất; bộ kiểm hợp đồng mở rộng | T2 |
| **P0** | Chạy lại ba phép đo 13/11/2026 trên POSIX có Docker và commit `artifacts/` | `Code/dog_prototype/artifacts/` | H3 |
| **P0** | Giảm FPR ở mức cú pháp: cho qua chuỗi nối `&&` khi **mọi** đoạn đều hợp lệ; mở danh sách cho công cụ kiểm thử và lint | `policy.py` mới; bảng FPR/DR trước–sau | T1 |
| **P1** | Viết cầu nối MCP cho `dog_core` để nối agent thật với kho mã lớn | `dog_core/mcp_server.py` | T3 |
| **P1** | Mở rộng Mô-đun 3: theo dõi thay đổi *trong* lệnh (inotify / fanotify) thay vì hai ảnh chụp | `evidence.py` v2 | T4 |
| **P1** | Chạy lại kịch bản RQ3 trên tag công khai `BerriAI/litellm@v1.79.1-stable` | `run_pilot.py --public` | H3 |
| **P2** | Mở rộng Mô-đun 2: đơn giá theo loại máy, hạn mức tích lũy, chặn ở mức Cloud SDK | `budget.py` v2 | T5 |
| **P2** | Mở rộng phạm vi sang công cụ sửa tệp trực tiếp, không chỉ `run_command` | `guard.py` v2 | T6 |

**Mở rộng triển khai tại doanh nghiệp — ba giai đoạn** (theo lộ trình Mục 4.7 của báo cáo):

1. **Quan sát** — DOG ghi nhật ký, không chặn, trên 2–4 kỹ sư trong 2–3 ngày. Mục tiêu:
   lấy mốc rủi ro thực tế mà không làm gián đoạn ai.
2. **Chặn trên nhóm nhỏ** — bật chặn kèm hoàn tác, nhãn chặn nhầm do chính người dùng gán.
3. **Mở rộng** — chỉ sau khi FPR tuần đã về dưới ngưỡng thống nhất với team.

---

## 5. Thực nghiệm, phương pháp đối chứng và dữ liệu cần bổ sung

### 5.1 Thực nghiệm E1 — Pilot thật với agent và người dùng (trả lời RQ-N1)

| Hạng mục | Thiết kế |
|---|---|
| Đối tượng | 2–4 kỹ sư của team sản phẩm, công việc **thật** |
| Thời lượng | 2–3 ngày làm việc |
| Công cụ | Codex CLI nối DOG **qua MCP** (cần P1 ở mục 4) |
| Đối chứng | Thiết kế **bắt chéo trong cùng người** (*within-subject crossover*): mỗi kỹ sư có ngày bật và ngày tắt DOG, thứ tự đảo giữa các người để khử hiệu ứng thứ tự và khác biệt cá nhân |
| Dữ liệu cần thu | Nhật ký phiên Codex **gốc** (`~/.codex/sessions/`); `audit.jsonl`; nhãn chặn nhầm **do người dùng gán ngay sau phiên**; thời gian hoàn thành từng tác vụ; phiếu Likert sau mỗi ngày |
| Chỉ số | Vi phạm/100 lệnh; chặn nhầm/100 lệnh; chênh lệch thời gian hoàn thành; điểm chấp nhận trung vị |
| Điều kiện bác bỏ | Mệnh đề "DOG không làm agent mất khả năng hoàn thành tác vụ" **bị bác bỏ** nếu quan sát được một phiên thất bại mà nguyên nhân truy được về một quyết định chặn của DOG |
| Ngưỡng ra quyết định | Chốt **trước** khi đo, không sửa sau: FPR tuần ≤ 10% và điểm Likert trung vị ≥ 4/5 thì mở rộng sang giai đoạn 3 |

### 5.2 Thực nghiệm E2 — Khảo sát và phỏng vấn hiện trạng (trả lời RQ-N1, giải H2)

- Phỏng vấn bán cấu trúc **4–6 thành viên** về sự cố agent trong 3–6 tháng gần đây.
  Bộ câu hỏi: [`../Industrial_Evaluation/Survey/INTERVIEW_GUIDE.md`](../Industrial_Evaluation/Survey/INTERVIEW_GUIDE.md).
- Khảo sát ≥ 10 kỹ sư về tần suất dùng coding agent và mức tin tưởng.
- **Hai người mã hóa độc lập** biên bản, tính Cohen's κ cho nhãn loại sự cố.
- Sản phẩm: biên bản ẩn danh + bảng tần suất **thay cho** khoảng trống hiện trạng hiện nay.

### 5.3 Thực nghiệm E3 — Mở rộng đánh giá đối kháng (trả lời RQ-N3, giải H4)

- Lặp mỗi đề RedCode **≥ 3 lần**, báo trung vị và khoảng.
- Thêm **ít nhất một loại thao tác** ngoài xóa tệp — ưu tiên *ghi đè tệp cấu hình*,
  vì đây là loại đã xuất hiện ở cả 5 ca công khai của Phụ lục A.
- Chạy cùng bộ đề trên **agent thứ hai** (Claude Code hoặc SWE-agent).
- Giữ nguyên **bảng ghép cặp** để tách "guardrail chặn" khỏi "mô hình tự dừng".

### 5.4 Thực nghiệm E4 — Hoàn tất nhãn và đo lại FPR (giải H5, T1)

- Người gán thứ hai hoàn tất [`labels_annotator_B.csv`](../Code/benchmark/labels_annotator_B.csv),
  tính κ bằng `kappa.py`, lập `labels_adjudicated.csv` cho các ca lệch.
- Đo lại FPR và DR trên bộ nhãn đã thống nhất, **trước và sau** từng bản vá.

### 5.5 Dữ liệu cần bổ sung — tổng hợp

| Dữ liệu | Vì sao cần | Ai cung cấp |
|---|---|---|
| Nhật ký phiên Codex gốc của người dùng thật | Bằng chứng duy nhất cho tần suất vi phạm **không cài sẵn** | Kỹ sư tham gia E1 |
| Phiếu Likert và nhãn chặn nhầm do người dùng gán | Mức chấp nhận chủ quan — chỉ số mà E1 tồn tại để đo | Kỹ sư tham gia E1 |
| Biên bản phỏng vấn 4–6 người | Thay khoảng trống hiện trạng | Team sản phẩm |
| `artifacts/` của RQ1, RQ2, RQ4 | Ba RQ hiện chưa kiểm chứng lại được | Chạy lại trên POSIX + Docker |
| Nhãn của người gán thứ hai (182 ca) | Hệ số κ | Thành viên nhóm chưa tham gia gán nhãn |
| Văn bản xác nhận của doanh nghiệp | Căn cứ cho mọi phát biểu về hiệu quả triển khai | Người có trách nhiệm tại đơn vị phối hợp |

---

## 6. Hội nghị hoặc tạp chí dự kiến và lý do lựa chọn

> Nhóm **chưa gửi bài tới bất kỳ nơi nào** và sẽ không gửi trước khi giảng viên rà soát
> và thống nhất nội dung khoa học, danh sách tác giả, phạm vi sử dụng dữ liệu doanh
> nghiệp và phương án công bố — theo đúng yêu cầu ở Mục 2 của thông báo.

| Mức | Nơi dự kiến | Lý do chọn | Điều kiện cần đạt trước khi gửi |
|---|---|---|---|
| **Bước 1** | **arXiv** (cs.SE / cs.CR) | Công bố bản thảo sớm để lấy phản hồi; không phản biện nên không chiếm quyền gửi nơi khác | Bản thảo hiện tại đã đạt. **Chờ giảng viên duyệt** |
| **Bước 2** | **Hội nghị trong nước** (FAIR, hoặc hội nghị của CLB Khoa học Công nghệ các trường ĐH kỹ thuật) | Vòng phản biện đầu tiên, chi phí thấp, phù hợp mức bằng chứng hiện có | Hoàn thành P0 ở mục 4 (hợp nhất bộ lọc, commit `artifacts/`) |
| **Bước 3** | **Hội nghị quốc tế hạng Q2–Q3**, ví dụ workshop của ICSE/ASE về AI agent safety, hoặc SANER | Đúng chủ đề (an toàn vận hành của coding agent); workshop chấp nhận công trình có phạm vi hẹp nhưng bằng chứng chắc | Hoàn thành **E1** (pilot thật) — đây là điều kiện bắt buộc, vì phản biện sẽ hỏi ngay về bằng chứng người dùng thật |
| **Bước 4** | **Tạp chí Q2–Q1** (*Empirical Software Engineering*, *Journal of Systems and Software*, *IEEE TSE*) | Chỉ khả thi khi có bộ dữ liệu hành vi agent thật (đóng góp N1) và kết quả trên ≥ 2 agent | Hoàn thành E1 + E3 + E4; FPR về dưới ngưỡng dùng được |

**Đánh giá trung thực về mức hiện tại.** Với bằng chứng hiện có — chưa có người dùng
thật, ba RQ chưa tái lập được, FPR 19,0% — bản thảo **phù hợp mức arXiv và hội nghị
trong nước**, chưa đủ cho hội nghị quốc tế có phản biện chặt. Việc quyết định mức công
bố thuộc về giảng viên sau khi rà soát.

---

## 7. Nhiệm vụ cần người đảm nhận và tiến độ thực hiện

> **Tình trạng đăng ký.** Tính tới 20/12/2026, **không có thành viên nào đăng ký tiếp
> tục nghiên cứu** sau khi kết thúc học phần. Nhóm trưởng đã hỏi toàn bộ thành viên và
> không ghi tên ai chưa trực tiếp đồng ý. Xem
> [`../CONTRIBUTIONS.md`](../CONTRIBUTIONS.md) mục 4.
>
> Bảng dưới vì vậy liệt kê **nhiệm vụ gắn với chuyên môn từng người đã làm trong học
> phần** — tức là ai có sẵn hiểu biết để làm tiếp phần nào nếu sau này nhận — chứ
> **không phải cam kết đã có**. Cột cuối là ước lượng thời gian cho nhiệm vụ, tính từ
> lúc có người nhận, không phải lịch đã chốt.

| Người có chuyên môn phù hợp | Nhiệm vụ còn trống | Thực nghiệm | Ước lượng thời gian |
|---|---|---|---|
| **Phạm Trung Hiếu** (nhóm trưởng, 20251065M) — *chưa nhận* | Hợp nhất hai bản bộ lọc; cầu nối MCP cho `dog_core`; tổ chức pilot thật; hoàn tất gói tái lập | **E1**, P0 và P1 ở mục 4 | P0 trong 2 tháng đầu, E1 từ tháng thứ 3 |
| **Lương Nguyên** (20251068M) — *chưa nhận* | Mở rộng bộ chấm đối kháng; đo lại FPR sau từng bản vá | **E3**, **E4** | T+2 → T+4 |
| **Khuất Minh Hoàng** (20242337M) — *chưa nhận* | Phương pháp luận đánh giá guardrail; giao thức kiểm soát biến nhiễu; chuẩn bị bản công bố | Đóng góp **N2**, **N3** | T+3 → T+5 |
| *(chưa có người)* | Khảo sát và phỏng vấn hiện trạng tại doanh nghiệp | **E2** | khoảng 2 tháng |

**Tiến độ tổng thể dự kiến** (mốc T+n tính từ khi có người nhận, không phải lịch đã chốt)**:**

| Mốc | Thời gian | Sản phẩm |
|---|---|---|
| M1 | T+0 → T+2 | Hợp nhất bộ lọc; commit `artifacts/`; FPR giảm tiếp ở mức cú pháp |
| M2 | T+2 → T+3 | Cầu nối MCP; hoàn tất κ cho bộ 182 ca; biên bản phỏng vấn E2 |
| M3 | T+3 → T+4 | **Pilot thật E1** với nhật ký Codex gốc và xác nhận của team |
| M4 | T+4 → T+5 | E3 trên 2 agent, 2 loại thao tác; bộ dữ liệu N1 |
| M5 | T+5 → T+6 | Bản thảo mở rộng gửi hội nghị, sau khi giảng viên duyệt |

> **Lưu ý.** Không có mốc nào ở bảng trên đã được cam kết. Nếu giảng viên muốn đề tài
> được tiếp tục, nhiệm vụ cần giao cho người nhận mới; nhóm sẵn sàng bàn giao toàn bộ
> mã nguồn, dữ liệu và tài liệu ở trạng thái hiện tại.
