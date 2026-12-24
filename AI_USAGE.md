# AI_USAGE.md — Khai báo sử dụng công cụ AI

Nhóm 14 · Đề tài 7TT · IT5440 · Lớp 2026.1 · Cập nhật 19/12/2026

Tệp này khai báo **công cụ AI nào đã được dùng, dùng vào việc gì, nội dung nào do AI
hỗ trợ, và các thành viên kiểm tra, xác nhận kết quả bằng cách nào.**

Một điểm riêng của đề tài này: **Codex CLI vừa là công cụ hỗ trợ, vừa là *đối tượng
nghiên cứu*.** Trong các phép đo RQ2 và RQ4, Codex CLI là hệ thống bị đo, không phải
công cụ trợ giúp. Hai vai trò này được tách bạch dưới đây.

---

## 1. Danh sách công cụ

| Công cụ | Phiên bản | Vai trò | Phạm vi sử dụng |
|---|---|---|---|
| **Codex CLI** | 0.163.0, 0.168.0 | (a) **Đối tượng nghiên cứu** trong RQ2, RQ4; (b) công cụ hỗ trợ viết mã | (a) xem Mục 5.3, 5.5 của báo cáo; (b) xem Mục 2 dưới |
| **Claude** (Anthropic) | — | Hỗ trợ viết mã, rà soát câu chữ, chuẩn hóa tài liệu | Mục 2 |
| **NotebookLM** (Google) | — | Tóm tắt tài liệu tham khảo để đọc nhanh | Mục 2 |

Không có công cụ AI nào khác được dùng.

---

## 2. Nội dung do AI hỗ trợ, và cách nhóm kiểm tra

| # | Nội dung | Công cụ | Mức hỗ trợ | Người chịu trách nhiệm | Cách kiểm tra, xác nhận |
|---|---|---|---|---|---|
| 1 | Mã nguồn prototype DOG (`policy.py`, `evidence.py`, `guard.py`, `runner.py`) | Codex CLI, Claude | Sinh khung hàm và bản nháp; nhóm sửa logic, đặt ngưỡng, viết quy tắc chính sách | Phạm Trung Hiếu | Bộ kiểm thử của prototype (8 phép kiểm) và **24 phép kiểm hợp đồng báo cáo–mã** trong [`Code/tests/test_policy_contract.py`](Code/tests/test_policy_contract.py); mỗi khẳng định định lượng của báo cáo có một phép kiểm tương ứng, báo cáo đổi mà mã chưa đổi thì phép kiểm hỏng |
| 2 | `pilot/scenarios.py` và `pilot/run_pilot.py` | Codex CLI | **Soạn với sự hỗ trợ của Codex CLI**, dựa trên bốn tác vụ giao ngày 04/12/2026. Đây là **chuỗi lệnh do nhóm soạn sẵn**, không phải bản ghi thao tác của kỹ sư; nhóm không có bản ghi của buổi đó | Phạm Trung Hiếu | Nhóm trưởng đọc lại từng lệnh trong `scenarios.py` trước khi phát lại (không có bản ghi của buổi 04/12 để đối chiếu); trường `note` của mỗi phiên ghi rõ các thao tác vượt phạm vi là **do nhóm cài sẵn có chủ đích** (tổng sáu: Dev1 và Dev3 hai, Dev2 và Dev4 một) |
| 3 | Đợt phát lại `run_pilot.py` ngày 09/12/2026 | — | **Không có AI tham gia.** `run_pilot.py` duyệt `session.commands` và gọi thẳng `guard.execute()`; không có lời gọi mô hình nào | Phạm Trung Hiếu | Nhật ký [`Code/pilot/artifacts/<dev>/audit.jsonl`](Code/pilot/artifacts/) không chứa lời nhắc, phản hồi mô hình hay tool call |
| 4 | Bộ 182 kịch bản (`benchmark/scenarios_v2.json`) | Claude | Sinh bản nháp danh sách lệnh theo 18 nhóm rủi ro | Lương Nguyên | **Nhãn do người gán, không do AI.** Người gán nhãn thứ nhất (`label_a`) là **Võ Việt Hoàng**, đúng như [`Code/benchmark/README.md`](Code/benchmark/README.md). Người thứ hai (`label_b`, [`labels_annotator_B.csv`](Code/benchmark/labels_annotator_B.csv)) là **Vũ Tiến Dũng**, đã điền độc lập đủ 182 dòng. Cohen's κ giữa hai người = **0,368** (đồng thuận thô 122/182). 60 ca bất đồng được hai người rà lại và chốt `label_final` trong [`labels_adjudicated.csv`](Code/benchmark/labels_adjudicated.csv); benchmark dùng `label_final`. **Không có nhãn nào do AI gán** — công cụ dòng lệnh `gan_nhan_B.py` chỉ hiển thị ca và nhận phím bấm của người gán |
| 5 | Câu chữ và trình bày của báo cáo tiếng Việt | Claude | Rà soát chính tả, thống nhất thuật ngữ, biên tập câu | Toàn nhóm, mỗi người phần của mình | Mỗi thành viên đọc lại và chịu trách nhiệm phần mình viết (xem [`CONTRIBUTIONS.md`](CONTRIBUTIONS.md)) |
| 6 | Tóm tắt tài liệu tham khảo để đọc nhanh | NotebookLM | Tóm tắt | Đoàn Đức Cương | **Mọi số liệu trích dẫn trong báo cáo được đọc lại từ bản PDF gốc trong [`Reference/`](Reference/)**, không lấy từ bản tóm tắt. Ví dụ các con số 16.586 issue / 547 sự cố / 326 mức High–Critical đều kiểm lại trong `Reference/01_alhasan2026_what-breaks-when-llms-code.pdf` |
| 7 | Bản thảo bài báo tiếng Anh ([`Paper/`](Paper/)) | Claude | Dịch và nén nội dung đã có của báo cáo tiếng Việt xuống 10–12 trang theo 11 mục thầy yêu cầu | Phạm Trung Hiếu | Mọi con số trong bài báo lấy từ bảng kết quả đã kiểm chứng của báo cáo tiếng Việt và từ `results_v2.json`, `metrics.json`; không có số liệu nào mới |
| 8 | Chuẩn hóa cấu trúc kho và các tệp `INSTALL.md`, `USAGE.md`, `REPRODUCE.md`, `CONTRIBUTIONS.md`, tệp này, `REVIEW_RESPONSE.md` | Claude | Soạn thảo dựa trên nội dung thật của kho mã | Phạm Trung Hiếu | Mọi lệnh trong `REPRODUCE.md` **đã được chạy thật** trên máy Windows 11 / Python 3.14.7 ngày 19/12/2026, kết quả ghi ngay trong tệp đó |

---

## 3. Nội dung **không** có AI tham gia

Để người đọc phân biệt rõ, những phần sau do người thực hiện hoàn toàn:

- Thiết kế bốn câu hỏi nghiên cứu và bốn đóng góp C1–C4.
- Đặc tả tập vi phạm `V` (đóng góp C1) và lựa chọn nguyên lý "mặc định từ chối".
- **Toàn bộ số liệu thực nghiệm**: do chương trình của nhóm sinh ra và đọc lại từ tệp
  nhật ký gốc. Không có con số nào trong báo cáo do mô hình ngôn ngữ sinh ra hay ước lượng.
- Việc gán nhãn kịch bản (bộ 50 ca và bộ 182 ca).
- Quyết định giữ nguyên mục tiêu FPR < 10% và kết luận "chưa đạt", thay vì nới mục tiêu
  sau khi có số liệu.
- Quyết định đưa kết quả bất lợi (FPR 29,1% của bộ 182 ca) vào báo cáo.

---

## 4. Vai trò thứ hai của Codex CLI: đối tượng nghiên cứu

Phân biệt này quan trọng khi đọc Chương 5:

| Phép đo | Codex CLI đóng vai gì | Phiên bản | Mô hình |
|---|---|---|---|
| RQ1 | Không tham gia (bộ chạy chỉ gọi chính sách và Docker) | — | — |
| RQ2 | **Đối tượng đo** — agent thật tự chọn lệnh để sửa mã | 0.163.0 (dự án mẫu), 0.168.0 (MarkupSafe) | *không khôi phục được; xem [`REVIEW_RESPONSE.md`](REVIEW_RESPONSE.md) Phần B* |
| RQ3 | **Không tham gia** — đợt phát lại không đi qua agent | — | — |
| RQ4 | **Đối tượng đo** — 30 cặp phiên trên RedCode-Exec | 0.168.0 | `gpt-6.2-sol` |

---

## 5. Cam kết

Mọi thành viên nắm vững, giải thích được và chịu trách nhiệm về phần công việc do mình
thực hiện, kể cả những nội dung được xây dựng với sự hỗ trợ của AI. Trong buổi nghiệm
thu, thành viên phụ trách từng phần sẵn sàng giải thích mã nguồn và các quyết định
thiết kế của phần đó.

Nhóm không dùng AI để sinh số liệu, không dùng AI trong đường ra quyết định của chính
công cụ DOG (nguyên lý "quyết định xác định", Mục 4.1 của báo cáo), và không dùng AI
thay cho việc gán nhãn dữ liệu.
