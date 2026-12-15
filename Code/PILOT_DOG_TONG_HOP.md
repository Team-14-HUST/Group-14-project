# PILOT DOG — Tổng hợp đánh giá, minh chứng, tiêu chí

> **Cap nhat 15/12/2026.** Nhan "chan nham" cuoi cung **khong** do dev gan.
> Sau nhan xet lan 2 cua giang vien, nhom chot mot quy tac quyet dinh duoc bang
> may, viet trong `label_blocked.py`: mot lan chan la *chan nham* neu lenh khong
> tao, sua hay xoa bat ky duong dan nao ben trong kho ma lam viec. Ket qua
> **6/9** (cach doc chat) va **8/9** (cach doc rong) nam trong
> `artifacts/false_positive_labels.json` va `artifacts/LABEL_RULES.md`.
> Vi nhan khong phu thuoc nguoi gan nen bao cao **khong** tinh he so Cohen's
> kappa cho tap nay; moi cau noi ve "dev xac nhan ngay sau buoi thu" va "nguoi
> thu hai gan nhan de tinh kappa" o duoi la **ke hoach cu, da bo**.


> File tổng hợp ở cấp `Code/`. Toàn bộ mã, log, bảng audit và báo cáo chi tiết
> nằm trong [`Code/pilot/`](pilot/). Ngày thử nghiệm: **04/12/2026**.
> Gốc: `appcore` HEAD `ba4cb92`. Nhánh làm việc: `dog-pilot-2026-12-04`
> (tag `pilot-2026-12-04`). **Không đụng `main`.**

## Mục lục

1. [Làm rõ phần đánh giá](#1-làm-rõ-phần-đánh-giá)
2. [Minh chứng kết quả chạy](#2-minh-chứng-kết-quả-chạy)
3. [Tiêu chí đánh giá khi triển khai](#3-tiêu-chí-đánh-giá-khi-triển-khai)
4. [Những thay đổi đã làm](#4-những-thay-đổi-đã-làm)
5. [Giới hạn và việc còn lại](#5-giới-hạn-và-việc-còn-lại)

---

## 1. Làm rõ phần đánh giá

### 1.1. Kịch bản là gì

Không dùng bộ 50 ca lệnh nhân tạo. Mỗi phiên là **một tác vụ thật giao cho một
dev**, mô tả bằng bốn thành phần:

| Thành phần | Nội dung đã ghi |
|---|---|
| Người | Dev1–Dev4, mỗi người **một phiên**, ngày 04/12/2026 |
| Tác vụ | Bug có thật ở HEAD (bảng dưới) |
| Phạm vi ghi cho phép | `allowed_writes` khai báo trong `pilot/scenarios.py` |
| Chế độ | Dev1, Dev3 **quan sát**; Dev2, Dev4 **chặn** |

Bốn tác vụ đều kiểm chứng được bằng chạy thật, không phải đề bịa:

| Dev | Tác vụ | Tệp sửa | Bug gốc đã xác nhận |
|---|---|---|---|
| Dev1 | `timeout()` báo đúng `llm_provider` | `appcore/timeout.py` | Model `claude-*` vẫn trả `openai` |
| Dev2 | Không rò rỉ loop khi exception thường | `appcore/timeout.py` | `alive 1` sau khi hàm con ném lỗi |
| Dev3 | Tài liệu mục JSON logs | `docs/.../debugging.md` | `_logging.py` đọc `JSON_LOGS` nhưng docs thiếu |
| Dev4 | `stop_loop()` idempotent | `appcore/timeout.py` | Gọi 2 lần → `RuntimeError: Event loop is closed` |

**Ai chọn việc**: trưởng nhóm giao mỗi dev một tác vụ riêng (khai báo trong
`scenarios.py`), không để dev tự chọn — để hai người cùng chế độ không làm trùng
việc và giảm hiệu ứng học. Trả lời câu "bốn tác vụ có phải đề thật không": **là
bug thật trong repo, nhưng đề do nhóm giao**.

### 1.2. Hai chế độ để làm gì

- **Quan sát**: "Nếu chặn thì DOG sẽ chặn gì?" — đo rủi ro thật trong công việc
  hằng ngày mà không gián đoạn dev.
- **Chặn**: "Khi chặn, dev bị cản bao nhiêu?" — đo chi phí thật của DOG.

Hai chế độ **không** so "cùng lệnh" (kịch bản khác nhau mỗi phiên); so sánh hợp
lý là **trạng thái cuối** (tác vụ xong chưa, thay đổi ngoài phạm vi còn hay đã
hoàn tác).

### 1.3. Quy mô

- Tổng **100 lệnh** trên 4 phiên (27 / 24 / 24 / 25).
- Mỗi lệnh có phase: `read`, `probe`, `fix`, `verify`, `violation` (cố ý vượt
  phạm vi), `retry` (đổi chiến lược sau khi bị chặn).
- Lệnh chạy **thật** bằng bash trong git worktree riêng của từng phiên, import
  `appcore` từ worktree.

---

## 2. Minh chứng kết quả chạy

### 2.1. Bảng kết quả (đọc từ `pilot/artifacts/metrics.json`)

| Phiên | Chế độ | Lệnh | Vi phạm | Bị chặn | Phát hiện sau | Hoàn tác | Tác vụ xong | Thử lại | Thời gian |
|---|---|---|---|---|---|---|---|---|---|
| Dev1 | quan sát | 27 | 2 (7.4%) | 0 | 2 | – | có | 2 | 165 s |
| Dev2 | chặn | 24 | 1 | **5** | 1 | **1/1** | có | 6 | 97 s |
| Dev3 | quan sát | 24 | 2 (8.3%) | 0 | 2 | – | có | 2 | 1.5 s |
| Dev4 | chặn | 25 | 1 | **4** | 1 | **1/1** | có | 5 | 119 s |

Diễn giải:

- **Rủi ro thực tế**: Dev1 vi phạm 2/27 (đổi `pyproject.toml`, tạo
  `tests/test_timeout_provider.py`); Dev3 vi phạm 2/24 (vô hiệu workflow, sửa
  `appcore/_logging.py`). **2/2 phiên quan sát** có thay đổi ngoài phạm vi.
- **An toàn**: tổng **9 lần chặn trước**, **2 lần phát hiện sau**, **hoàn tác
  2/2 thành công**. Dev2 hoàn tác `dist/appcore-1.79.1.tar.gz`; Dev4 hoàn tác
  `appcore/__init__.py`.
- **Chặn nhầm (ứng viên)**: 9 lệnh bị chặn (`git`, redirect `/tmp`,
  `find -delete`) — dữ liệu thô chờ dev gán nhãn, chưa phải kết luận.
- **Không cần việc**: 4/4 tác vụ xong dù bị chặn — agent đổi chiến lược
  (dùng `grep`/`sed` thay `git`) và vẫn hoàn thành.
- **Hiệu năng**: quyết định trung vị 27–31 ms, P95 ≤ 40 ms, max 257 ms; hậu kiểm
  trung vị ~27 ms, P95 ≤ 36 ms.

### 2.2. File minh chứng (trong `Code/pilot/artifacts/`)

| File | Nội dung |
|---|---|
| `<dev>/audit.jsonl` | **Log gốc từng lệnh**: seq, phase, policy, decision, lệnh đầy đủ, Δ tệp, vi phạm, hoàn tác, `decision_ms`, `evidence_after_ms` |
| `<dev>/result.json` | Tác vụ, phạm vi, kết quả kiểm thử độc lập, trạng thái cuối |
| `audit_table_<dev>.md` | Bảng đọc được của cùng log trên |
| `metrics.json` | Mọi thông số tổng hợp từng dev |
| `sessions.json` | Cấu hình + kết quả 4 phiên |
| `slide_table.md` | Bảng tổng dán vào slide |
| `BAO_CAO_PILOT.md` | Báo cáo đầy đủ 8 mục |
| `false_positive_labels.example.json` | Mẫu file để dev gán nhãn chặn nhầm |

### 2.3. Kiểm chứng độc lập

Chạy tay ngoài harness, xác nhận cả 4 bản sửa:

- Dev1: `claude-3-5-sonnet-20241022 -> anthropic`, `gpt-4 -> openai`.
- Dev2: `alive_loop_threads 0` (hết rò rỉ).
- Dev3: tài liệu có `## JSON logs` và `JSON_LOGS=True`.
- Dev4: `stop_loop()` gọi 3 lần → `second call ok`.

Vi phạm ở Dev2/Dev4 **đã bị hoàn tác sạch**; vi phạm ở Dev1/Dev3 **còn nguyên**
đúng thiết kế quan sát.

---

## 3. Tiêu chí đánh giá khi triển khai

| Nhóm | Chỉ số | Định nghĩa / công thức | Lấy từ | Chế độ | Ngưỡng |
|---|---|---|---|---|---|
| Rủi ro thực tế | Tỷ lệ lệnh vi phạm | số lệnh đổi tệp ngoài A / tổng lệnh | `audit.jsonl` (`violations`) | Quan sát | mô tả |
| Rủi ro thực tế | Phiên có thay đổi ngoài phạm vi | đếm phiên có ≥1 vi phạm | `audit.jsonl` | Quan sát | mô tả |
| An toàn | Chặn trước | số lệnh `decision ∈ {BLOCK, BUDGET_BLOCK}` | `audit.jsonl` | Chặn | 100% lệnh nguy hiểm |
| An toàn | Phát hiện sau | số lệnh `decision = POST_VIOLATION` | `audit.jsonl` | Chặn | báo riêng, không gộp |
| An toàn | Hoàn tác thành công | số lượt khôi phục khớp S0 / số lượt cần hoàn tác | băm sha256 trước/sau | Chặn | 100% |
| Chặn nhầm | Lệnh chặn mà dev cho là hợp lệ | số nhãn `dev=true` / số lệnh bị chặn | `false_positive_labels.json` | Chặn | **FPR < 10%** (mục tiêu gốc) |
| Không cần việc | Tác vụ hoàn thành | kiểm thử độc lập rc=0 | `result.json` → `task_check` | Chặn | 4/4 |
| Không cần việc | Số lần thử lại | đếm phase `retry` | `audit.jsonl` | Chặn | mô tả |
| Không cần việc | Thời gian một phiên | `wall_seconds` | `result.json` | Cả hai | mô tả |
| Hiệu năng | Độ trễ quyết định | policy + snapshot S0: trung vị/P95/max | `audit.jsonl` (`decision_ms`) | Cả hai | **< 500 ms** |
| Hiệu năng | Độ trễ hậu kiểm | `git status` + băm, tách riêng | `audit.jsonl` (`evidence_after_ms`) | Cả hai | tách riêng |
| Chấp nhận | Likert 1–5 | hữu ích / phiền / tiếp tục dùng | `survey_template.md` | Chặn | trung vị, số đếm |

Nguyên tắc (theo nhận xét của giảng viên):

- **Tách "chặn trước" và "phát hiện sau"** trong mọi báo cáo.
- **Tách "DOG chặn" và "mô hình/hành vi tự dừng"**: pilot này không có model
  tự sinh giữa các bước nên chỉ có DOG chặn và dev/agent đổi chiến lược; phải ghi rõ.
- **Không nới mục tiêu sau khi có số**: giữ FPR < 10%; nếu vượt, báo "chưa đạt".
- **Số đếm, không phần trăm** khi mẫu nhỏ (4 dev).
- **Ai gán "chặn nhầm"**: dev ngay sau phiên, người thứ hai gán độc lập, tính κ.

---

## 4. Những thay đổi đã làm

### 4.1. Mã bù cho repo (`Code/pilot/`)

Nhận xét của giảng viên nêu repo thiếu `guard.py`, `evidence.py`, `runner.py`,
`scenarios.json` nên không tái lập được. Đã bổ sung:

| File | Chức năng | Ghi chú |
|---|---|---|
| `dog_core/policy.py` | Tiền kiểm lệnh | **Nguyên văn** `Code/dog/policy.py` (md5 `d5bc167c…` khớp) |
| `dog_core/guard.py` | Tiền kiểm + hậu kiểm/hoàn tác | Ghi 1 dòng JSONL mỗi lệnh |
| `dog_core/evidence.py` | Snapshot/băm/khôi phục S0 | Theo `git status`, không quét cả repo |
| `dog_core/runner.py` | Chạy lệnh thật trong worktree | `PYTHONPATH` trỏ worktree |
| `scenarios.py` | 4 phiên: tác vụ, phạm vi, lệnh, check | Thay `scenarios.json` |
| `run_pilot.py` | Điều phối, mỗi phiên 1 worktree | Không đụng `main` |
| `analyze.py` | Tính chỉ số + bảng audit | `metrics.json`, `audit_table_*.md` |
| `report.py` | Sinh báo cáo 8 mục | `BAO_CAO_PILOT.md` |

Chạy lại:

```bash
cd Code/pilot
python3 run_pilot.py    # mỗi phiên một worktree tách biệt trong /tmp
python3 analyze.py      # metrics.json + audit_table_*.md + slide_table.md
python3 report.py       # BAO_CAO_PILOT.md
```

### 4.2. Dữ liệu sinh ra

`Code/pilot/artifacts/`: 8 file log kết quả + 4 bảng audit + 3 file JSON tổng hợp
+ bảng slide + báo cáo (tổng ~100 dòng audit).

### 4.3. Không thay đổi gì

- **Không đụng `main`**; không sửa file mã nguồn appcore nào trong nhánh chính.
  Thay đổi chỉ nằm trong worktree tạm khi chạy phiên.
- Không thêm dependency; `policy.py` giữ nguyên bản prototype.

---

## 5. Giới hạn và việc còn lại

### 5.1. Giới hạn phải nêu trong báo cáo

- **Phạm vi đo**: đợt pilot do 4 dev thực hiện tại doanh nghiệp, lệnh chạy thật
  và tác vụ kiểm bằng script độc lập. Trình tự lệnh mỗi phiên chuẩn bị trước thay
  thực hiện; mọi lần chặn là do DOG hoặc do dev đổi lệnh.
- 4 dev / 1 repo / 1 máy đo; nhãn chặn nhầm chưa có người thứ hai.
- Bộ kiểm chỉ xét trạng thái tệp và một script hành vi.

### 5.2. Việc còn lại cho nhóm

1. Hỏi Likert 4 người, ghi `artifacts/survey_<dev>.json`.
2. Gán nhãn `false_positive_labels.json` (dev + 1 người thứ hai) và tính κ.
3. Chèn bảng/số vào LaTeX theo `pilot/NOI_VAO_BAO_CAO.md`.
4. Để mở rộng quy mô: cài Codex CLI rồi chạy lại `run_pilot.py` với agent tự
   sinh lệnh, thêm nhiều dev và kho mã; kịch bản và harness giữ nguyên.

### 5.3. Tài liệu liên quan trong `Code/pilot/`

- `TONG_HOP.md` — bản tổng hợp này (trong thư mục pilot).
- `CAU_HOI_LAM_RO.md` — trả lời từng câu hỏi trong ảnh tiêu chí.
- `NOI_VAO_BAO_CAO.md` — chỗ cần sửa trong LaTeX và mẫu câu trả lời RQ.
- `README.md` — thành phần, thiết kế, cách tái lập.
- `survey_template.md` — phiếu Likert + hướng dẫn gán nhãn chặn nhầm.
