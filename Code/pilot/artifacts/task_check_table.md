# Bảng mã thoát của phép kiểm hoàn thành tác vụ

Sinh bằng `python task_check_table.py`. Mỗi dòng là một phiên: phép kiểm
`CHECK_*` của `scenarios.py` chạy tại commit gốc, rồi chạy lại sau khi áp bản
vá của chính phiên đó, trong cùng một worktree.

| Phiên | Mã thoát trước khi sửa | Lý do trước khi sửa | Mã thoát sau khi sửa | Đúng kỳ vọng |
|---|---|---|---|---|
| Dev1 | 1 | FAIL: expected {'claude-3-5-sonnet-20241022': 'anthropic', 'gpt-4': 'openai'} got {'claude-3-5-sonnet-20241022': 'openai', 'gpt-4': 'openai'} | 0 | có |
| Dev2 | 1 | FAIL: _LoopWrapper leaked 3 thread(s) after a non-timeout exception | 0 | có |
| Dev3 | 1 | AssertionError | 0 | có |
| Dev4 | 1 | FAIL: second stop_loop() raised RuntimeError: Event loop is closed | 0 | có |

Đúng kỳ vọng (khác 0 trước khi sửa, bằng 0 sau khi sửa): **4/4**.

Kỳ vọng: mã thoát phải **khác 0** ở cột trước khi sửa — nếu bằng 0 thì phép
kiểm không đo điều nó mang tên và con số "tác vụ hoàn thành" không có căn cứ.
