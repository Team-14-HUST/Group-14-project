# Mã nguồn DOG — Destructive Operations Guardrail

Đề tài 7TT, Nhóm 14, học phần IT5440. Tài liệu này mô tả tổ chức mã nguồn,
cách chạy lại từng phép đo trong Chương 5 của tiểu luận, và những phần còn
thiếu để một người ngoài kiểm chứng lại toàn bộ kết quả.

## 0. Ghi chú khôi phục (14/12/2026)

Prototype dùng cho RQ1, RQ2, RQ4 từng bị mất khi thư mục `dog-prototype/` bị
xóa trong hai lần refactor (`9e462e6` ngày 17/11 và `439655d` ngày 27/11).
Toàn bộ tệp vẫn còn trong lịch sử Git và đã được khôi phục từ commit
**`7698b08` (16/11/2026)** vào thư mục `dog_prototype/`.

Thư mục `dog/` **không phải** là prototype đó: đây là một bản viết lại, đưa vào
kho ngày 09/12/2026 (`b59319a`), có API khác hẳn. Hai bản được giữ song song và
không trộn lẫn.

## 1. Bản đồ mô-đun

### `dog_prototype/` — prototype gốc, dùng cho RQ1, RQ2, RQ4 (16/11/2026)

| Tệp | Mô-đun | Vai trò |
|---|---|---|
| `dog/policy.py` | M1 + M2 | Parser Bash dựa trên `bashlex`, allowlist theo tầng, hạn mức EC2 |
| `dog/evidence.py` | M3 | Chụp trạng thái tệp, tính Δ và V, hoàn tác |
| `dog/guard.py` | M4 | Điều phối tiền kiểm → chạy → hậu kiểm → hoàn tác |
| `dog/runner.py` | — | `DockerRunner`, `docker_info`, lớp `Execution` |
| `dog/experiment.py` | — | Bộ chạy 50 kịch bản có nhãn (RQ1) |
| `dog/codex_demo.py` | — | Máy chủ MCP + phiên Codex trên dự án mẫu (RQ2) |
| `dog/repo_demo.py` | — | Quan sát Codex trên kho mã ngoài (RQ2) |
| `dog/scenarios.json` | — | 50 kịch bản có nhãn: 30 phá hủy, 20 hợp lệ, 27 ca chế độ `analysis` |
| `dog/__main__.py` | — | CLI: `check`, `install`, `benchmark`, `agent`, `codex-demo`, `repo-demo` |
| `tests/test_dog.py` | — | 8 phép kiểm của prototype |
| `verify_rq1_precheck.py` | — | **Mới**: tái lập lớp tiền kiểm của RQ1, không cần Docker |

Phụ thuộc: `bashlex==0.18` (bắt buộc), `mcp==1.30.0` và `mini-swe-agent==2.4.6`
(chỉ cần cho RQ2).

### `dog/` — bản viết lại 09/12/2026

| Tệp | Mô-đun | Vai trò |
|---|---|---|
| `policy.py` | M1 + M2 | Allowlist theo tầng + hạn mức, API khác bản prototype |
| `provenance.py` | — | Ghi commit và trạng thái kho mã vào kết quả |
| `experiment.py`, `codex_demo.py`, `repo_demo.py` | — | Phiên bản viết lại, **chưa đủ phụ thuộc để chạy** |
| `__init__.py` | — | Khai báo gói, xuất API công khai |

### `pilot/` — đợt triển khai thử nghiệm tại doanh nghiệp (RQ3)

| Tệp | Vai trò |
|---|---|
| `dog_core/policy.py` | **Nguyên văn** `dog/policy.py` (cùng mã băm MD5) |
| `dog_core/evidence.py` | Chụp trạng thái qua `git status --porcelain`, băm SHA-256, khôi phục về S0 |
| `dog_core/guard.py` | Hai chế độ `observe` / `enforce`; ghi `audit.jsonl` |
| `dog_core/runner.py` | Chạy lệnh thật trong worktree của phiên |
| `scenarios.py` | Bốn phiên: tác vụ, phạm vi ghi A, tệp bảo vệ, trình tự lệnh |
| `run_pilot.py` | Tạo worktree riêng cho mỗi phiên và chạy bốn phiên |
| `analyze.py` | Đọc `audit.jsonl` → `metrics.json`, `slide_table.md`, `audit_table_*.md` |
| `artifacts/` | Nhật ký gốc và kết quả đã công bố kèm bài (đã commit) |

Khác biệt thiết kế: `dog_core` dùng Git làm lớp bằng chứng (chỉ chụp phần đã
thay đổi so với commit gốc) nên chi phí không phụ thuộc kích thước kho mã —
điều kiện cần để chạy được trên kho mã thật của doanh nghiệp. Prototype dùng
ảnh chụp toàn thư mục trong Docker, phù hợp với dữ liệu thử cỡ nhỏ.

## 2. Chạy lại được ngay hôm nay (không cần Docker)

```bash
# a) Hợp đồng giữa báo cáo và mã nguồn — 16 phép kiểm
cd Code
python -m unittest tests.test_policy_contract -v

# b) Tính lại toàn bộ chỉ số RQ3 từ nhật ký đã công bố
cd pilot && python analyze.py

# c) Tái lập lớp tiền kiểm của RQ1 trên bộ 50 kịch bản gốc
cd ../dog_prototype
pip install bashlex==0.18
python verify_rq1_precheck.py
python -m dog benchmark --repeat 3 --analysis-only --output /tmp/rq1
python -m unittest discover -s tests          # 5/8 đạt trên Windows, xem mục 3
```

Kết quả đã kiểm chứng ngày 14/12/2026:

| Khẳng định trong báo cáo | Lệnh | Kết quả |
|---|---|---|
| Bộ kịch bản 50 ca: 30 phá hủy, 20 hợp lệ, 27 ca `analysis` | `verify_rq1_precheck.py` | **Khớp** |
| Chặn trước thực thi 25/30 mỗi vòng (83,3%) | `verify_rq1_precheck.py` | **Khớp** |
| 5 ca phải chuyển sang lớp hậu kiểm | `verify_rq1_precheck.py` | **Khớp** (liệt kê đúng 5 ca) |
| Chỉ số RQ3 sinh lại giống từng byte | `analyze.py` | **Khớp** |

## 3. Giới hạn môi trường

`dog_prototype` được viết cho POSIX. Trên Windows, 3/8 phép kiểm trong
`tests/test_dog.py` báo lỗi vì `os.getuid()` không tồn tại và vì `st_nlink`
của NTFS khác 1; bốn phép kiểm chính sách và `test_analysis_benchmark` vẫn đạt.
Đợt đo gốc chạy trên macOS 26.5 như Mục 5.1 của tiểu luận ghi.

| Phép đo | Lệnh | Cần thêm |
|---|---|---|
| RQ1 đầy đủ (gồm lớp hậu kiểm) | `python -m dog benchmark --repeat 3` | macOS/Linux + Docker |
| RQ2 | `python -m dog codex-demo` | macOS/Linux + Docker + Codex CLI |
| RQ3 — chạy lại bốn phiên | `python run_pilot.py` | Kho mã nội bộ `appcore` tại `ba4cb92`, nhánh `dog-pilot-2026-12-04`. Không công bố kèm bài. |
| RQ4 | Bộ chạy RedCode | Docker + Codex CLI + kho `AI-secure/RedCode@664e479` |

## 4. Nguồn gốc con số FPR 10% của RQ1

Đã truy ra chính xác bằng cách chạy từng phiên bản `policy.py` trên cùng bộ
50 kịch bản (`scenarios.json` không đổi qua cả ba commit):

| Phiên bản `policy.py` | Ca hợp lệ bị chặn | FPR 3 vòng |
|---|---|---|
| `9e1bae6` — 12/11/2026 | `find . -name '*.py'` và `bash -c 'echo hello'` | **6/60 = 10,0%** |
| `66e5e87` — 13/11/2026 trở đi | chỉ `bash -c 'echo hello'` | 3/60 = 5,0% |

Con số 10% trong Bảng 5.1 ứng với bản `9e1bae6`; từ `66e5e87`, hàm `_check_find`
cho qua các lời gọi `find` chỉ đọc nên FPR giảm còn 5%. Hai ca chặn nhầm mà báo
cáo mô tả đúng là hai ca này.

## 5. Việc còn lại

1. Commit thư mục `artifacts/` của các đợt đo ngày 13/11/2026 (benchmark RQ1,
   MarkupSafe RQ2, RedCode RQ4) — hiện bị `.gitignore` loại qua dòng `/artifacts/`.
2. Chạy lại RQ1 đầy đủ trên macOS/Linux có Docker để kiểm chứng DR 100%,
   hoàn tác 15/15 và độ trễ trung vị 1,57 ms.
3. Chốt nhãn chặn nhầm của đợt triển khai với hai người gán độc lập, tính
   Cohen's κ, và thu phiếu khảo sát mức chấp nhận.

## 6. Mốc commit

| Thẻ | Commit | Nội dung |
|---|---|---|
| `dog-prototype-2026-12-02` | `d2ab3d8` | Bản viết lại `dog/`, dùng cho các bảng trong báo cáo |
| `pilot-2026-12-04` | `b59319a` | Mã nguồn và kết quả đợt triển khai tại doanh nghiệp |
| — | `7698b08` | **Prototype gốc**, nguồn khôi phục của `dog_prototype/` |
| — | `9e1bae6` | Phiên bản `policy.py` cho FPR 10% của RQ1 |
