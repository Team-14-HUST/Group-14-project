# scripts — Chương trình hỗ trợ

| Tệp | Công dụng | Chạy |
|---|---|---|
| `check_env.py` | Kiểm tra Python, `bashlex`, Docker, Codex CLI; báo máy chạy được tới **Mức A** hay **Mức B** | `python Code/scripts/check_env.py` |
| `run_examples.py` | Chạy cả ba kịch bản thử của `USAGE.md` + bộ kiểm hợp đồng | `python Code/scripts/run_examples.py` |
| `make_tables.py` | **Sinh lại** `Experiments/tables/` từ `results_v2.json` và `metrics.json` | `python Code/scripts/make_tables.py` |
| `demo_bao_ve.py` | Hai ca trình diễn cho buổi bảo vệ: lệnh `git` có cờ nguy hiểm bị chặn, và hoàn tác giữ phần việc chưa commit | `python Code/scripts/demo_bao_ve.py` |

`make_tables.py` đảm bảo các bảng trong `Experiments/tables/` **không có con số viết
tay**: chạy lại bất cứ lúc nào để kiểm tra bảng còn khớp dữ liệu hay không.

`demo_bao_ve.py` chạy được trên Windows, không cần Docker, in tiếng Việt không dấu để
không vỡ font console. Ca 1 đưa `git status --porcelain`, `git ls-remote --exec=…`,
`git grep -Oid x`, `sort -o out f.txt` qua `CommandPolicy` và in quyết định kèm lý do;
ca 2 tạo kho Git tạm, ghi nội dung chưa commit vào một tệp ngoài phạm vi, cho `Guard`
ghi đè tệp đó, rồi in nội dung trước và sau khi hoàn tác.

Cả bốn chỉ cần thư viện chuẩn Python (`check_env.py` phát hiện `bashlex` nhưng không cần nó).
