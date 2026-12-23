# Evaluation Scripts — Chương trình tính chỉ số

Nhóm 14 · Đề tài 7TT · IT5440

| Chương trình | Vị trí | Đầu vào | Đầu ra | Chạy được ngay |
|---|---|---|---|---|
| `analyze.py` | [`../../Code/pilot/analyze.py`](../../Code/pilot/analyze.py) | 4 × `audit.jsonl` | `metrics.json`, `slide_table.md`, `audit_table_*.md` | Có |
| `label_blocked.py` | [`../../Code/pilot/label_blocked.py`](../../Code/pilot/label_blocked.py) | `audit.jsonl` + quy tắc trong `LABEL_RULES.md` | `false_positive_labels.json` | Có |
| `run_benchmark.py` | [`../../Code/benchmark/run_benchmark.py`](../../Code/benchmark/run_benchmark.py) | `scenarios_v2.json` | `results/results_v2.json` | Có |
| `kappa.py` | [`../../Code/benchmark/kappa.py`](../../Code/benchmark/kappa.py) | 2 bộ nhãn | Cohen's κ | **chưa chạy được** — thiếu nhãn người B |
| `verify_rq1_precheck.py` | [`../../Code/dog_prototype/verify_rq1_precheck.py`](../../Code/dog_prototype/verify_rq1_precheck.py) | `scenarios.json` | Báo cáo tiền kiểm RQ1 | (cần `bashlex`) |
| `experiment.py` | [`../../Code/dog_prototype/dog/experiment.py`](../../Code/dog_prototype/dog/experiment.py) | `scenarios.json` | `artifacts/benchmark/result.json` | cần Docker |
| `test_policy_contract.py` | [`../../Code/tests/test_policy_contract.py`](../../Code/tests/test_policy_contract.py) | — | 24 phép kiểm hợp đồng báo cáo–mã | Có |
| `make_tables.py` | [`../../Code/scripts/make_tables.py`](../../Code/scripts/make_tables.py) | `results_v2.json`, `metrics.json` | [`../tables/`](../tables/) | Có |

## Bộ kiểm hợp đồng báo cáo ↔ mã nguồn

`test_policy_contract.py` kiểm tra trực tiếp **các khẳng định định lượng của báo cáo**:
nội dung ba tầng của Bảng 4.1, hệ quả `cp`/`mv` chỉ có ở `development`, hạn mức `B = 2`
tính bằng số máy, tập cú pháp được chấp nhận, quy tắc `find`, và bốn phép kiểm mới cho
bản vá `_check_git` / `_check_copy_target`.

**Nếu mã nguồn đổi mà báo cáo chưa đổi, phép kiểm tương ứng hỏng.**

Hiện có **24 phép kiểm**, tất cả đạt. *(Diễn biến: bản nộp lần 2 ghi nhầm là 21 trong khi
thực tế có 19; bản vá cờ ngày 23/12/2026 thêm 5 phép kiểm, thành 24 — xem
[`../../REVIEW_RESPONSE.md`](../../REVIEW_RESPONSE.md) Phần C và Phần D.)*

**Hạn chế:** bộ này kiểm `Code/dog/policy.py` — **bản viết lại**, không phải bản
prototype đã sinh số liệu RQ1, RQ2, RQ4. Việc cho phép kiểm hợp đồng chạy trên đúng bản
đã sinh số liệu là việc còn lại, nêu ở Mục 6.4 của báo cáo.
