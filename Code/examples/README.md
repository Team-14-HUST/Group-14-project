# examples — Kịch bản chạy thử

Ba kịch bản chạy thử hoàn chỉnh theo Mục 3.3 của thông báo.
Mô tả đầy đủ (dữ liệu vào, lệnh, kết quả mong đợi, cách đọc kết quả):
[`../../USAGE.md`](../../USAGE.md) mục 4.

| Tệp | Kịch bản |
|---|---|
| `example1_check_commands.py` | **Kịch bản 1** — lọc 31 lệnh, phủ trường hợp thường / biên / không xử lý được |
| `input_commands.txt` | Dữ liệu đầu vào của kịch bản 1 |

Kịch bản 2 và 3 dùng chương trình có sẵn:

| Kịch bản | Lệnh |
|---|---|
| **2** — tính lại chỉ số RQ3 | `cd ../pilot && python analyze.py && python label_blocked.py` |
| **3** — bộ 182 kịch bản | `cd ../benchmark && python run_benchmark.py` |

**Chạy cả ba một lượt:**
```bash
python ../scripts/run_examples.py
```
Kỳ vọng: `5/5 bước đạt.`
