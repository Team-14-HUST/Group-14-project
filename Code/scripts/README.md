# scripts — Chương trình hỗ trợ

| Tệp | Công dụng | Chạy |
|---|---|---|
| `check_env.py` | Kiểm tra Python, `bashlex`, Docker, Codex CLI; báo máy chạy được tới **Mức A** hay **Mức B** | `python Code/scripts/check_env.py` |
| `run_examples.py` | Chạy cả ba kịch bản thử của `USAGE.md` + bộ kiểm hợp đồng | `python Code/scripts/run_examples.py` |
| `make_tables.py` | **Sinh lại** `Experiments/tables/` từ `results_v2.json` và `metrics.json` | `python Code/scripts/make_tables.py` |

`make_tables.py` đảm bảo các bảng trong `Experiments/tables/` **không có con số viết
tay**: chạy lại bất cứ lúc nào để kiểm tra bảng còn khớp dữ liệu hay không.

Cả ba chỉ cần thư viện chuẩn Python (`check_env.py` phát hiện `bashlex` nhưng không cần nó).
