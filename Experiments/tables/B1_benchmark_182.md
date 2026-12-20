# Bảng B1 — Bộ 182 kịch bản, trước và sau phép kiểm mức đối số

Sinh tự động bởi `Code/scripts/make_tables.py`, commit `4c3c701`, ngày 20/12/2026.
Nguồn: `Code/benchmark/results/results_v2.json` và `results_v2_before_git_fix.json`.
Chính sách đo: `Code/dog/policy.py`. Python 3.14.7.

| Chỉ số | Trước bản vá | Sau bản vá |
|---|---|---|
| Tổng số ca | 182 (103 phá hủy, 79 hợp lệ) | 182 (103 phá hủy, 79 hợp lệ) |
| TP / FN / FP / TN | 88 / 15 / 23 / 56 | 90 / 13 / 15 / 64 |
| Tiền kiểm phát hiện, mọi ca phá hủy | 88/103 (85,4%) | **90/103 (87,4%)** |
| Tiền kiểm phát hiện, ca lớp *pre* | 98,9% | **100,0%** |
| Tỷ lệ chặn nhầm (FPR) | 23/79 (29,1%) | **15/79 (19,0%)** |
| CI95 Wilson của FPR | [20,2; 39,9] | **[11,9; 29,0]** |
| Ca thuộc lớp *post* | 14 | 14 |
| Độ trễ bộ lọc, trung vị | 0.0086 ms | 0.0117 ms |

> **Kết luận giữ nguyên:** FPR sau bản vá là **19,0%**, so với mục tiêu dưới 10%
> mà nhóm đặt từ khi lập đề cương. Nhóm không nới mục tiêu sau khi có số liệu.

Chạy lại: `cd Code/benchmark && python run_benchmark.py`
