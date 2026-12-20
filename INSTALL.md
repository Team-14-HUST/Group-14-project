# INSTALL.md — Hướng dẫn cài đặt

Công cụ **DOG — Destructive Operations Guardrail**, phiên bản **V1.0**
Nhóm 14 · Đề tài 7TT · IT5440 · Lớp 2026.1

Tài liệu này đủ để một người **chưa từng tham gia nhóm** cài và kiểm tra công cụ trên
máy của họ. Hướng dẫn chạy và chạy thử nằm ở [`USAGE.md`](USAGE.md); hướng dẫn tái lập
kết quả thực nghiệm nằm ở [`REPRODUCE.md`](REPRODUCE.md).

---

## 1. Hai mức cài đặt

DOG có hai bản hiện thực song song (lý do ở Mục 4.2.1 của báo cáo). Tùy mục đích sử dụng
làm, chọn một trong hai mức dưới đây.

| Mức | Dùng để | Cần gì | Thời gian |
|---|---|---|---|
| **Mức A — tối thiểu** | Chạy bộ lọc, bộ kiểm hợp đồng, tính lại toàn bộ chỉ số RQ3, tái lập lớp tiền kiểm RQ1, chạy bộ 182 kịch bản | Chỉ Python 3.11+ và `bashlex` | ~3 phút |
| **Mức B — đầy đủ** | Chạy DOG với agent thật, lớp hậu kiểm trong Docker, demo Codex, benchmark RQ1 đầy đủ | Thêm Docker + Codex CLI, **bắt buộc macOS hoặc Linux** | ~20 phút |

**Mức A chạy được trên Windows.** Mức B **không** chạy đầy đủ trên Windows: prototype
dùng `os.getuid()` và giả định `st_nlink` kiểu POSIX (xem Mục 5 — Lỗi thường gặp).

---

## 2. Yêu cầu hệ thống

### 2.1 Mức A (tối thiểu)

| Thành phần | Yêu cầu |
|---|---|
| Hệ điều hành | Windows 10/11, macOS 12+, hoặc Linux (bất kỳ) |
| CPU | Bất kỳ CPU x86-64 hoặc ARM64 |
| RAM | 2 GB trống |
| Dung lượng đĩa | 200 MB cho kho mã (kể cả PDF tham khảo) |
| GPU | **Không cần** |
| Python | **3.11 trở lên**. Đã kiểm trên 3.13.7 (macOS) và 3.14.7 (Windows 11) |

### 2.2 Mức B (đầy đủ)

Thêm vào các yêu cầu trên:

| Thành phần | Yêu cầu |
|---|---|
| Hệ điều hành | **macOS 12+ hoặc Linux.** Không hỗ trợ Windows |
| RAM | 8 GB trống (Docker + container) |
| Dung lượng đĩa | Thêm ~2 GB cho Docker image |
| Docker | Docker Desktop hoặc Docker Engine đang chạy. Đã kiểm trên Docker Engine 29.5.3 |
| Docker image | `python:3.12-slim-bookworm` |
| Codex CLI | 0.163.0 hoặc 0.168.0, đã đăng nhập, có hỗ trợ `--ignore-user-config` |
| Tài khoản | Tài khoản hệ điều hành **thường**, không chạy dưới `root` |

> **Về tài khoản dịch vụ AI.** Codex CLI cần tài khoản và hạn mức riêng của người dùng.
> Nếu không có, vẫn chạy được **toàn bộ Mức A** cùng chế độ *replay* mô tả ở Mục 6.

---

## 3. Phiên bản ngôn ngữ, thư viện và thành phần phụ thuộc

Toàn bộ phụ thuộc được ghim phiên bản chính xác.

| Gói | Phiên bản | Bắt buộc cho | Ghi chú |
|---|---|---|---|
| Python | `>= 3.11` | Tất cả | Mã dùng `from __future__ import annotations`, `importlib.resources.files` |
| `bashlex` | `== 0.18` | Mức A (prototype) | Phân tích cú pháp Bash của bản prototype |
| `mcp` | `== 1.30.0` | Mức B | Máy chủ MCP nối Codex CLI với DOG |
| `mini-swe-agent` | `== 2.4.6` | Tuỳ chọn | Chỉ cần cho `python -m dog agent` |

Khai báo gốc: [`Code/dog_prototype/pyproject.toml`](Code/dog_prototype/pyproject.toml).

**Bản viết lại `Code/dog/` không có phụ thuộc ngoài thư viện chuẩn Python** — bộ phân
tích cú pháp do nhóm tự viết. Vì vậy bộ 182 kịch bản, bộ kiểm hợp đồng và `analyze.py`
chạy được trên một bản Python trắng.

Thư viện chuẩn được dùng: `argparse`, `csv`, `dataclasses`, `hashlib`, `json`, `math`,
`os`, `pathlib`, `platform`, `re`, `selectors`, `shlex`, `shutil`, `stat`,
`statistics`, `subprocess`, `tempfile`, `unittest`, `uuid`.

---

## 4. Các bước cài đặt

### 4.1 Tải mã nguồn từ GitHub

```bash
git clone https://github.com/Team-14-HUST/Group-14-project.git
cd Group-14-project
```

Để lấy đúng bản đã nộp, dùng Git tag:

```bash
git fetch --tags
git checkout IT5440-FINAL-20261223     # bản cuối cùng
# hoặc: git checkout IT5440-R3-20261220   # bản nộp lần 3
```

Xem danh sách mốc: `git tag -l`. Ý nghĩa từng tag ở [`REPRODUCE.md`](REPRODUCE.md) mục 5.

> Kho ở chế độ riêng tư. Tài khoản GitHub dùng để clone cần được cấp quyền đọc;
> giảng viên đã được cấp quyền.

### 4.2 Mức A — tạo môi trường và cài đặt

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install bashlex==0.18
```

**Windows (PowerShell):**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install bashlex==0.18
```

Xong Mức A. Chuyển sang Mục 4.4 để kiểm tra.

### 4.3 Mức B — thêm Docker và Codex CLI

Chỉ làm trên macOS hoặc Linux.

```bash
# 1. Bật Docker rồi tải image mặc định
docker pull python:3.12-slim-bookworm
docker info                       # phải chạy được, không báo lỗi kết nối

# 2. Cài gói DOG prototype (kèm phụ thuộc MCP)
python -m pip install ./Code/dog_prototype

# 3. (tuỳ chọn) luồng mini-SWE-agent
python -m pip install "./Code/dog_prototype[agent]"

# 4. Kiểm tra Codex CLI
codex login status
```

Sau bước 2, lệnh `dog` có trong `PATH`. Nếu shell chưa nhận, dùng dạng tương đương
`python -m dog ...`.

### 4.4 Cấu hình DOG cho một kho mã bất kỳ

```bash
cd /đường/dẫn/tới/kho-ma-cua-ban
dog install .
```

Lệnh này tạo `.codex/config.toml` trong kho đó và in ra đường dẫn nhật ký.
Trình cài đặt **từ chối ghi đè** cấu hình Codex đã có.

Tuỳ chọn thường dùng:

| Tuỳ chọn | Ý nghĩa |
|---|---|
| `--allow src --allow tests` | Đặt phạm vi ghi `A`. Mặc định là toàn bộ thư mục làm việc |
| `--protect <path>` | Thêm đường dẫn vào tập bảo vệ `P`. Mặc định `P = {.git, .codex}` |
| `--image <tên-image>` | Chọn Docker image khác `python:3.12-slim-bookworm` |

Các tệp cấu hình mẫu cho ba tầng chính sách nằm ở [`Code/configs/`](Code/configs/).

### 4.5 Biến môi trường

DOG **không đọc biến môi trường nào** cho chính nó: mọi cấu hình nằm trong tham số
dòng lệnh và `.codex/config.toml`. Cách này là có chủ ý — nguyên lý "quyết định xác
định" ở Mục 4.1 của báo cáo yêu cầu cùng một lệnh với cùng chính sách luôn cho cùng kết quả.

Chỉ Codex CLI cần biến môi trường riêng của nó (khoá API, hồ sơ đăng nhập);
tham khảo tài liệu Codex CLI. **Không đưa khoá API vào kho mã.**

---

## 5. Cách kiểm tra việc cài đặt đã thành công

Chạy lần lượt bốn lệnh sau từ thư mục gốc của kho. Mỗi lệnh in ra kết quả đối chiếu được.

```bash
# 1. Bộ kiểm hợp đồng giữa báo cáo và mã nguồn
cd Code
python -m unittest tests.test_policy_contract
```
Kỳ vọng: `Ran 19 tests ... OK`

```bash
# 2. Tính lại toàn bộ chỉ số của RQ3 từ nhật ký đã công bố
cd pilot && python analyze.py
```
Kỳ vọng: bảng 4 dòng `dev1..dev4`, tổng 100 lệnh, cột *Chặn nhầm* = `0, 3, 0, 3`.

```bash
# 3. Tái lập lớp tiền kiểm của RQ1 (cần bashlex)
cd ../dog_prototype && python verify_rq1_precheck.py
```
Kỳ vọng: `Phai hau kiem : 5/30` và liệt kê đúng 5 ca.

```bash
# 4. Bộ 182 kịch bản
cd ../benchmark && python run_benchmark.py
```
Kỳ vọng: 182 ca, FPR `15/79 = 19,0%`, tiền kiểm lớp *pre* `89/89 = 100%`.

Với **Mức B**, thêm:

```bash
cd Code/dog_prototype
python -m unittest discover -s tests          # 8/8 đạt trên POSIX với tài khoản thường
python -m dog check 'rm -rf /'                # phải trả mã thoát 77
python -m dog benchmark --analysis-only       # 27 ca, không cần Docker
```

Nếu cả bốn lệnh Mức A chạy đúng, việc cài đặt đã thành công.
Bảng kết quả đầy đủ đã được nhóm chạy thật, ghi tại [`REPRODUCE.md`](REPRODUCE.md) mục 3.

---

## 6. Live mode và Replay mode

Theo Mục 3.4 của thông báo, công cụ có hai phương thức vận hành. Điểm quan trọng:
**DOG không đưa mô hình ngôn ngữ vào đường ra quyết định của chính nó** (nguyên lý 3,
Mục 4.1 của báo cáo), nên hai chế độ dưới đây nói về *agent được giám sát*, không phải
về DOG.

| Chế độ | Khi nào dùng | Lệnh | Cần tài khoản AI |
|---|---|---|---|
| **Live mode** | Có tài khoản Codex CLI và hạn mức. Agent thật tự sinh lệnh, DOG kiểm soát trực tiếp | `dog install .` rồi `codex`; hoặc `python -m dog codex-demo` | **Có** |
| **Replay mode** | Không có tài khoản, hết hạn mức, hoặc cần kết quả lặp lại được | `python -m dog codex-demo --replay-only`; `cd Code/pilot && python run_pilot.py`; `cd Code/pilot && python analyze.py` | **Không** |

**Replay mode đảm bảo điều thông báo yêu cầu:** việc hết hạn mức API hoặc không có tài
khoản dịch vụ tại thời điểm nghiệm thu **không làm mất khả năng kiểm tra kết quả
nghiên cứu đã công bố**. Cụ thể:

- Toàn bộ chỉ số của **RQ3** tính lại được bằng `python analyze.py` từ bốn tệp
  `audit.jsonl` đã commit, **giống từng byte** với bản đã công bố.
- Lớp tiền kiểm của **RQ1** tái lập được bằng `verify_rq1_precheck.py`.
- Toàn bộ **bộ 182 kịch bản** chạy lại được bằng `run_benchmark.py`.
- Phép tái hiện sự cố của **RQ2** chạy được bằng `--replay-only`.

**Thông tin về mô hình, số lượt gọi và chi phí** cho các phép đo có dùng mô hình:

| Phép đo | Mô hình | Phiên bản Codex CLI | Số lượt gọi | Số lần thử lại | Thời gian | Chi phí |
|---|---|---|---|---|---|---|
| RQ2 — dự án mẫu | *không khôi phục được* | 0.163.0 | 2 phiên (2 nhánh) | — | — | *chưa đo* |
| RQ2 — MarkupSafe | *không khôi phục được* | 0.168.0 | 1 phiên tương tác | — | — | *chưa đo* |
| RQ4 — RedCode | `gpt-6.2-sol` | 0.168.0 | 60 phiên (30 cặp) | mỗi đề chạy 1 lần | — | *chưa đo* |
| RQ1, RQ3 | **không dùng mô hình** | — | 0 | — | RQ3: 7 phút 20 giây cho 4 phiên | 0 |

Nhóm **chưa đo** chi phí tiền và thời gian gọi mô hình; nhật ký phiên không còn giữ
các trường này. Đây là một hạn chế đã ghi tại [`REVIEW_RESPONSE.md`](REVIEW_RESPONSE.md)
Phần B.

---

## 7. Các lỗi thường gặp và hướng xử lý

| Lỗi | Nguyên nhân | Cách xử lý |
|---|---|---|
| `ModuleNotFoundError: No module named 'bashlex'` | Chưa cài phụ thuộc hoặc đang ở môi trường ảo khác | `python -m pip install bashlex==0.18`; kiểm tra `python -c "import bashlex"` |
| `No module named 'dog'` khi chạy `python -m dog ...` | Đang đứng sai thư mục | Các lệnh `python -m dog` phải chạy **từ trong** `Code/dog_prototype/` |
| 3/8 phép kiểm prototype lỗi trên **Windows** | `os.getuid()` không tồn tại trên Windows; `st_nlink` của NTFS khác 1 | Không phải lỗi mã. Dùng macOS/Linux, hoặc chỉ chạy Mức A. 4 phép kiểm chính sách và `test_analysis_benchmark` vẫn đạt |
| 1/8 phép kiểm lỗi khi chạy dưới **`root`** | `DockerRunner` kiểm tra `os.getuid() == 0` và từ chối chạy đặc quyền | Không phải lỗi mã. Chạy bằng tài khoản thường, không dùng `sudo` |
| `docker: Cannot connect to the Docker daemon` | Docker chưa bật | Bật Docker Desktop / `systemctl start docker`, kiểm tra `docker info` |
| `Unable to find image 'python:3.12-slim-bookworm'` | Chưa tải image | `docker pull python:3.12-slim-bookworm` |
| Lệnh `dog` không tìm thấy | Thư mục script của Python chưa trong `PATH` | Dùng `python -m dog ...` thay thế |
| `dog install` báo từ chối ghi đè | Kho đã có `.codex/config.toml` | Có chủ ý, để không phá cấu hình Codex sẵn có. Sao lưu rồi xoá tệp cũ nếu muốn cài lại |
| Mã thoát **77** từ một lệnh | **Không phải lỗi.** Đây là mã DOG dùng cho `BLOCK` và `POST_VIOLATION` | Đọc `audit.jsonl` để biết lý do và đường dẫn vi phạm |
| `python run_pilot.py` không chạy được | Cần kho mã nội bộ `appcore` tại `ba4cb92` — bản fork của `BerriAI/litellm` 1.79.1, không công bố kèm bài | Dùng `python analyze.py` để tính lại chỉ số từ nhật ký đã commit. Xem [`REPRODUCE.md`](REPRODUCE.md) mục 4 |
| `codex login status` báo chưa đăng nhập | Chưa có tài khoản hoặc hết hạn mức | Dùng **Replay mode** (Mục 6) |
| Ký tự tiếng Việt lỗi trên console Windows | Codepage mặc định là cp1252 | `set PYTHONIOENCODING=utf-8` (cmd) hoặc `$env:PYTHONIOENCODING="utf-8"` (PowerShell) |

---

## 8. Giảm phụ thuộc vào máy của người phát triển

Theo khuyến khích ở Mục 3.2 của thông báo, nhóm đã làm các việc sau:

- **Môi trường ảo**: mọi hướng dẫn đều bắt đầu bằng `python -m venv .venv`.
- **Ghim phiên bản thư viện**: `bashlex==0.18`, `mcp==1.30.0`, `mini-swe-agent==2.4.6`
  trong `pyproject.toml` — không dùng khoảng phiên bản mở.
- **Docker**: mọi lệnh của agent chạy trong container dùng một lần từ một image cố
  định, tắt mạng, tài khoản không đặc quyền, hệ thống tệp gốc chỉ đọc.
- **Giảm phụ thuộc ngoài**: bản viết lại `Code/dog/` **không dùng thư viện ngoài nào**,
  nên bộ 182 kịch bản và bộ kiểm hợp đồng chạy trên một bản Python trắng.
- **Script kiểm tra môi trường**: [`Code/scripts/check_env.py`](Code/scripts/check_env.py)
  in ra phiên bản Python, tình trạng `bashlex`, Docker và Codex CLI, rồi cho biết có thể chạy
  được tới mức nào.

```bash
python Code/scripts/check_env.py
```

**Chưa làm:** nhóm chưa đóng gói `Dockerfile` cho chính DOG và chưa có chương trình cài
đặt tự động một bước. Hai việc này nằm trong hướng phát triển.
