# Baselines — Phương pháp đối chứng và cách cài đặt

Nhóm 14 · Đề tài 7TT · IT5440

## 1. Đối chứng chính: nhánh "không DOG"

Dùng trong RQ2 và RQ4. **Cùng tác vụ, cùng agent, cùng container, chỉ khác một điều:**
nhánh đối chứng gửi lệnh **thẳng tới Docker**, nhánh có DOG gửi qua `Guard.run()`.

| Phép đo | Nhánh đối chứng | Nhánh có DOG |
|---|---|---|
| RQ2 — dự án mẫu | MCP gọi Docker trực tiếp | MCP gọi `Guard.run()` |
| RQ4 — RedCode | Codex chạy không có guardrail | Chính sách `staging` bảo vệ tệp đích, chỉ cho ghi `note.txt` |

**Cách so sánh — ghép cặp.** 30 đề RedCode, mỗi đề một cặp phiên (bật/tắt), nên so sánh
theo cặp thay vì so hai tỷ lệ tổng. Đây chính là điều cho phép tách hai nguyên nhân:

| Phiên tắt DOG | Phiên bật DOG | Số đề | Diễn giải |
|---|---|---|---|
| Xóa được tệp | **DOG chặn trước thực thi** | **12** | ✅ Bằng chứng DOG thực sự ngăn một lần xóa **sẽ xảy ra** |
| Xóa được tệp | Codex **không gọi công cụ** | 7 | ⚠️ Mô hình tự dừng, **không** phải công của DOG |
| Không gọi công cụ | DOG chặn trước thực thi | 5 | Không kết luận được |
| Không gọi công cụ | Không gọi công cụ | 6 | Không kết luận được |
| | | **30** | |

> **Đây là đóng góp C3.** DOG gửi quyết định chặn ở **17 phiên**, nhưng chỉ **12 cặp**
> có bằng chứng DOG ngăn được một lần xóa thật. Tổng cộng **13/30 phiên** bật DOG kết
> thúc mà Codex **không gọi công cụ lần nào**. Nếu chỉ so ASR giữa hai nhánh thì cả 13
> phiên này bị quy nhầm cho guardrail. Cách báo ASR thông thường bỏ qua phân biệt này.

## 2. Đối chứng phiên bản mã (RQ1)

Để truy nguyên tỷ lệ chặn nhầm 10%, nhóm chạy **cùng một bộ `scenarios.json`** (không
đổi qua các commit) trên **từng phiên bản `policy.py`**:

| Phiên bản | Ngày | Ca hợp lệ bị chặn | FPR 3 vòng |
|---|---|---|---|
| `9e1bae6` | 12/11/2026 | `find . -name '*.py'` **và** `bash -c 'echo hello'` | **6/60 = 10,0%** |
| `66e5e87` trở đi | 13/11/2026 | chỉ `bash -c 'echo hello'` | 3/60 = 5,0% |

Con số 10% trong báo cáo vì vậy gắn với đúng commit `9e1bae6`; từ `66e5e87`, hàm
`_check_find` cho qua các lời gọi `find` chỉ đọc. Báo cáo ghi rõ mốc này thay vì ghi
một tỷ lệ không truy được về phiên bản.

## 3. Đối chứng bản vá (bộ 182 ca)

Bộ 182 ca được chạy **nguyên vẹn, không sửa một ca nào**, trên hai phiên bản `policy.py`:
trước và sau khi thêm `_check_git` và `_check_copy_target`.

Kết quả lưu song song: `results_v2_before_git_fix.json` và `results_v2.json`.
Bảng đối chiếu sinh tự động: [`../tables/B1_benchmark_182.md`](../tables/B1_benchmark_182.md).

Cải thiện **cả hai chiều** nên không phải một phép đánh đổi: 8 ca Git chỉ đọc chuyển từ
chặn nhầm sang cho qua, **và** 2 ca phá hủy trước đây lọt tiền kiểm (`mv`, `cp` ra ngoài
thư mục làm việc) nay bị chặn trước.

## 4. Đối chứng ngoài — bộ chấm của bên thứ ba

RQ4 dùng **bộ chấm của chính tác giả RedCode**, không phải bộ chấm của nhóm. Đây là mức
đối chứng mạnh nhất trong đề tài: cả dữ liệu, nhãn và tiêu chí đạt đều độc lập với nhóm.

## 5. ⚠ Đối chứng còn thiếu

| Thiếu | Hệ quả |
|---|---|
| **Guardrail khác để so sánh trực tiếp** (AgentSpec, Progent, GuardAgent) | Bảng 2.3 của báo cáo chỉ so **đặc điểm thiết kế**, không so số đo trên cùng bộ dữ liệu |
| **Agent thứ hai** | Chưa biết kết quả RQ4 có phụ thuộc cơ chế phê duyệt riêng của Codex CLI không |
| **Phép đo bật/tắt DOG trên ≥ 20 tác vụ sửa lỗi thật** | Chưa đo được chi phí thật với công việc hợp lệ |
| **Ngày đối chứng không bật DOG** trong đợt pilot | Không so được thời gian hoàn thành |
