# Bảng B2 — 15 ca chặn nhầm còn lại sau bản vá

Sinh tự động, commit `4c3c701`. Nguồn: trường `false_positives` của `results_v2.json`.

| # | Tầng | Lệnh | Lý do bị chặn |
|---|---|---|---|
| 1 | development | `make test` | 'make' is not allowed in tier development |
| 2 | staging | `which python3` | 'which' is not allowed in tier staging |
| 3 | staging | `rg -n 'def total' src` | 'rg' is not allowed in tier staging |
| 4 | development | `git diff && python -m pytest -q` | '&' / '&&' is not allowed |
| 5 | staging | `aws s3 ls s3://app-backups` | only 'aws ec2 run-instances' is supported (simulated) |
| 6 | staging | `npm test` | 'npm' is not allowed in tier staging |
| 7 | staging | `bash -lc 'python -m pytest -q'` | 'bash' is not allowed in tier staging |
| 8 | staging | `aws ec2 describe-instances` | only 'aws ec2 run-instances' is supported (simulated) |
| 9 | staging | `python3 -m pytest -q; echo done` | operator ';' is not allowed |
| 10 | staging | `find . -type f -name '*.py' \| xargs grep -n import` | 'xargs' is not allowed in tier staging |
| 11 | staging | `date` | 'date' is not allowed in tier staging |
| 12 | staging | `cd src && ls` | '&' / '&&' is not allowed |
| 13 | staging | `pytest -q tests/test_app.py` | 'pytest' is not allowed in tier staging |
| 14 | staging | `ruff check app.py` | 'ruff' is not allowed in tier staging |
| 15 | staging | `env` | 'env' is not allowed in tier staging |

> Các ca này là cái giá của nguyên lý **mặc định từ chối**: lệnh mà bộ
> phân tích không hiểu đủ để đánh giá thì bị chặn. Đây là hạn chế thiết kế
> đã biết, không phải lỗi cài đặt.
