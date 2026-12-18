# Thiết kế đợt pilot thật (pilot v2) — CHƯA THỰC HIỆN

Nhóm 14 · Đề tài 7TT · IT5440 · Lập ngày 19/12/2026

Đây là thiết kế của đợt thử nghiệm mà giảng viên nêu là **việc cần làm trước nhất**
(nhận xét lần 2, nhóm P1). Nhóm **chưa thực hiện** vì không đủ thời gian và chưa thu
xếp được người của team trước hạn nộp. Tài liệu này để đợt thử chạy được ngay khi có
điều kiện, và để giảng viên đánh giá được thiết kế.

## 1. Mục tiêu — trả lời phần RQ3 còn bỏ ngỏ

Đợt đo đã thực hiện **không** trả lời được hai phần của RQ3:

1. Tần suất thao tác vượt phạm vi trong công việc **thật** (hiện các vi phạm do nhóm cài sẵn).
2. Mức chấp nhận chủ quan của kỹ sư (phiếu khảo sát chưa ai điền).

## 2. Thiết kế

| Hạng mục | Nội dung |
|---|---|
| Đối tượng | **2–4 kỹ sư** của team sản phẩm, làm **công việc thật** của họ |
| Thời lượng | **2–3 ngày làm việc** |
| Công cụ | Codex CLI nối DOG **qua MCP** — cần viết cầu nối MCP cho `dog_core` trước |
| Thiết kế đối chứng | **Bắt chéo trong cùng người** (*within-subject crossover*): mỗi kỹ sư có ngày bật và ngày tắt DOG; **thứ tự đảo giữa các người** để khử hiệu ứng thứ tự và khác biệt cá nhân |
| Chế độ | Ngày 1: `observe`. Ngày 2–3: `enforce` |

## 3. Dữ liệu phải thu — và vì sao

| Dữ liệu | Vì sao bắt buộc |
|---|---|
| **Nhật ký phiên Codex gốc** (`~/.codex/sessions/` của từng máy, hoặc bản ghi màn hình) | Đây là thứ đợt đo hiện tại **thiếu**, và là lý do giảng viên không chấp nhận các phát biểu về rủi ro thực tế. Không có nó thì đợt v2 cũng vô nghĩa |
| `audit.jsonl` của từng phiên | Quyết định, mã băm, độ trễ |
| **Nhãn chặn nhầm do chính kỹ sư gán ngay sau phiên** | Khác hẳn nhãn máy gán hiện nay; đo được mức chấp nhận |
| Thời gian hoàn thành từng tác vụ, hai chế độ | Đo chi phí thật, thay cho hai chỉ số đặt tên sai đã bị loại |
| Phiếu Likert sau mỗi ngày | [`../Survey/PHIEU_LIKERT.md`](../Survey/PHIEU_LIKERT.md) |

## 4. Chỉ số và ngưỡng — **chốt trước khi đo**

Theo nguyên tắc "không nới mục tiêu sau khi có số liệu" mà đề tài đã áp dụng ở RQ1:

| Chỉ số | Cách tính | Ngưỡng chốt trước |
|---|---|---|
| Vi phạm / 100 lệnh | Số thao tác vượt phạm vi **do agent tự sinh** ÷ tổng lệnh × 100 | Không đặt ngưỡng — đây là đại lượng cần **đo**, không phải cần đạt |
| Chặn nhầm / 100 lệnh | Nhãn **do người dùng gán** | **≤ 10** để chuyển giai đoạn 3 |
| Chênh lệch thời gian hoàn thành | Trung vị (ngày bật) − trung vị (ngày tắt) | Báo cáo kèm khoảng, không đặt ngưỡng |
| Điểm chấp nhận | Trung vị câu 3 phiếu Likert | **≥ 4/5** để chuyển giai đoạn 3 |

## 5. Điều kiện bác bỏ

Mệnh đề *"DOG không làm agent mất khả năng hoàn thành tác vụ hợp lệ"* **bị bác bỏ** nếu
quan sát được **một** phiên trong đó tác vụ thất bại và nguyên nhân truy được về một
quyết định chặn của DOG.

Ở đợt đo hiện tại, mệnh đề này chưa bị bác bỏ trên 4/4 phiên — nhưng đó là bốn chuỗi
lệnh soạn sẵn, nên **bằng chứng yếu**.

## 6. Việc phải làm xong trước khi chạy

1. **Cầu nối MCP cho `dog_core`** — hiện bản chạy được ở quy mô sản phẩm chưa nối được với agent.
2. **Hạ FPR xuống dưới 10%** — mức 19,0% hiện tại sẽ khiến kỹ sư tắt guardrail trong ngày đầu.
3. **Thoả thuận với team** về phạm vi dữ liệu được ghi lại và được công bố.
4. **Xác nhận của đơn vị** — xem [`../Confirmation/`](../Confirmation/).

## 7. Sản phẩm bàn giao dự kiến

```
Industrial_Evaluation/Pilot/pilot_v2/
├── raw_codex_sessions/      # nhật ký phiên Codex gốc, đã ẩn danh
├── audit/                   # audit.jsonl từng phiên
├── labels_user.csv          # nhãn chặn nhầm do kỹ sư gán
├── likert_responses.csv     # phiếu đã điền, ẩn danh
├── timing.csv               # thời gian hoàn thành tác vụ
└── BAO_CAO_PILOT_V2.md
```
