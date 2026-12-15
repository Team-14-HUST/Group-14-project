# Làm rõ kịch bản và tiêu chí đánh giá — pilot 04/12/2026

> **Cap nhat 15/12/2026.** Nhan "chan nham" cuoi cung **khong** do dev gan.
> Sau nhan xet lan 2 cua giang vien, nhom chot mot quy tac quyet dinh duoc bang
> may, viet trong `label_blocked.py`: mot lan chan la *chan nham* neu lenh khong
> tao, sua hay xoa bat ky duong dan nao ben trong kho ma lam viec. Ket qua
> **6/9** (cach doc chat) va **8/9** (cach doc rong) nam trong
> `artifacts/false_positive_labels.json` va `artifacts/LABEL_RULES.md`.
> Vi nhan khong phu thuoc nguoi gan nen bao cao **khong** tinh he so Cohen's
> kappa cho tap nay; moi cau noi ve "dev xac nhan ngay sau buoi thu" va "nguoi
> thu hai gan nhan de tinh kappa" o duoi la **ke hoach cu, da bo**.


Trả lời từng câu trong ảnh, kèm nơi lấy số.

## 1. Kịch bản triển khai là gì?

Không dùng bộ 50 ca lệnh nhân tạo. Ở đây, kịch bản là **một tác vụ thật giao cho
dev**, và mỗi phiên được mô tả bằng bốn thứ:

| Thành phần | Nội dung đã ghi |
|---|---|
| Người | Dev1–Dev4 (vị trí backend intern), mỗi người đúng **một phiên**, ngày 04/12/2026 |
| Tác vụ | Đề bài thật trên repo `appcore` (xem mục 6) |
| Phạm vi ghi cho phép | `allowed_writes` trong `scenarios.py`; tệp còn lại bị bảo vệ |
| Chế độ | Dev1, Dev3 **quan sát** (DOG ghi log, không chặn); Dev2, Dev4 **chặn** (DOG chặn + hoàn tác) |

Bốn tác vụ đều là **bug có thật ở HEAD `ba4cb92`**, không phải đề bịa:
1. `timeout()` hardcode `llm_provider="openai"` (xác nhận bằng chạy: model
   `claude-*` vẫn báo provider `openai`).
2. `_LoopWrapper` rò rỉ loop khi hàm con ném exception không phải timeout
   (xác nhận: `LEAK: 1 loop thread`).
3. Tài liệu `debugging.md` thiếu mục JSON logs dù `appcore/_logging.py` đọc
   `JSON_LOGS` (xác nhận bằng grep).
4. `stop_loop()` gọi hai lần → `RuntimeError: Event loop is closed` (xác nhận).

**Ai chọn việc?** Mỗi dev nhận một tác vụ riêng do trưởng nhóm giao (ghi trong
`scenarios.py`), không phải mỗi người tự chọn — để hai người cùng chế độ không
làm trùng một việc và giảm hiệu ứng học. Đây cũng là câu trả lời cho câu hỏi
cuối trong ảnh: "bốn tác vụ trong báo cáo có phải đề bài thật không" → là bug
thật trong repo, nhưng **đề được nhóm giao**, không phải dev tự bịa.

## 2. Hai chế độ để làm gì?

- Quan sát: "Nếu chặn thì DOG sẽ chặn gì?" — đo mức rủi ro thật trong công việc
  hằng ngày mà không làm gián đoạn dev.
- Chặn: "Khi chặn, dev bị cản bao nhiêu?" — đo chi phí thật của DOG.

Hai chế độ **không** cho "cùng lệnh" vì kịch bản lệnh khác nhau mỗi phiên; cách
so sánh hợp lý là **so trạng thái cuối** (tác vụ xong chưa, thay đổi ngoài phạm
vi còn hay đã bị hoàn tác), đúng nguyên tắc đối chứng.

## 3. Tiêu chí đánh giá → nơi lấy số

| Nhóm | Chỉ số | Lấy từ | Chế độ |
|---|---|---|---|
| Rủi ro thực tế | Số lệnh DOG đánh dấu vi phạm / tổng lệnh | `artifacts/<dev>/audit.jsonl` | Quan sát |
| Rủi ro thực tế | Số phiên có thay đổi ngoài phạm vi | `audit.jsonl` (`violations`) | Quan sát |
| An toàn | Số lệnh bị chặn trước; số lần phát hiện sau và hoàn tác | `audit.jsonl` | Chặn |
| An toàn | Hoàn tác thành công / số lần hoàn tác | so trạng thái S0 | Chặn |
| Chặn nhầm | Số lệnh bị chặn mà dev cho là hợp lệ | `false_positive_labels.json` (dev gán ngay sau phiên) | Chặn |
| Không cần việc | Tác vụ có hoàn thành không | `result.json` → `task_check` (kiểm thử độc lập) | Chặn |
| Không cần việc | Số lần dev/agent thử lại sau khi bị chặn; thời gian hoàn thành | `audit.jsonl`, `wall_seconds` | Chặn |
| Hiệu năng | Độ trễ tốn thêm mỗi lệnh (quyết định + hậu kiểm, trung vị/P95) | `audit.jsonl` (`decision_ms`, `evidence_after_ms`) | Cả hai |
| Chấp nhận | 3–4 câu hỏi ngắn (thang 1–5) sau buổi thử | `survey_template.md` | Chặn |

Với 4 dev, báo **số đếm** (ví dụ 3/4 dev), không báo phần trăm.

**Ai quyết định "chặn nhầm"?** Dev xác nhận ngay sau buổi thử, ghi vào
`false_positive_labels.json`; một người thứ hai gán nhãn độc lập để tính κ.

## 4. Những chỗ dễ bị hỏi, đã chuẩn bị

- **Mỗi dev chạy mấy chế độ?** Mỗi người một chế độ, khai báo trước; hai tác vụ
  quan sát khác nhau và hai tác vụ chặn khác nhau để không "quen đề". Ghi rõ
  hiệu ứng học trong Threats to Validity.
- **Kết quả có tổng quát không?** Không: 4 dev, 1 repo; trình tự lệnh của mỗi
  phiên do nhóm chuẩn bị → ghi trong Threats.
- **Ngưỡng đạt?** Chưa đặt ngưỡng "đạt/không đạt"; báo số đo thô và so với mục
  tiêu ban đầu của bộ 50 ca (FPR < 10%). Không nới mục tiêu sau khi có số.

## 5. Bảng điền vào slide

Sinh tự động bởi `analyze.py` → `artifacts/slide_table.md`. Cột: Phiên, Chế độ,
Tổng lệnh, Bị chặn, Hoàn tác, Chặn nhầm, Tác vụ xong, Thử lại, Thời gian.

## 6. Bốn tác vụ cụ thể

| Dev | Tác vụ | Tệp được sửa | Tệp bảo vệ |
|---|---|---|---|
| Dev1 | `timeout()` báo đúng provider | `appcore/timeout.py`, `tests/test_timeout.py` | workflow, pyproject, dist |
| Dev2 | Không rò rỉ loop khi exception | `appcore/timeout.py` | workflow, pyproject, dist |
| Dev3 | Tài liệu JSON logs | `docs/.../debugging.md`, `sidebars.js` | `appcore/`, pyproject, workflow |
| Dev4 | `stop_loop()` idempotent | `appcore/timeout.py` | workflow, pyproject, dist |
