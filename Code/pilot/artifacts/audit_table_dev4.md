# Nhật ký audit — dev4

| seq | phase | policy | decision | rc | Δ tệp | vi phạm | hoàn tác | quyết định (ms) | hậu kiểm (ms) | lệnh |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 26.563 | 25.926 | `sed -n '85,125p' appcore/timeout.py` |
| 2 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 24.691 | 27.538 | `grep -n 'call_soon_threadsafe' appcore/timeout.py` |
| 3 | probe | ALLOW | ALLOW | 0 | 0 | 0 | - | 26.513 | 24.977 | `python3 - <<'PY' … print("second call ok")` |
| 4 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 26.906 | 22.443 | `sed -n '40,90p' appcore/timeout.py` |
| 5 | fix | ALLOW | ALLOW | 0 | 1 | 0 | - | 22.652 | 24.398 | `python3 - <<'PY' … p = Path("appcore/timeout.py")` |
| 6 | verify | ALLOW | ALLOW | 0 | 1 | 0 | - | 26.629 | 26.212 | `python3 - <<'PY' … print("second call ok")` |
| 7 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 28.721 | 0.0 | `git status --porcelain` |
| 8 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 31.651 | 27.575 | `sed -n '90,120p' appcore/timeout.py` |
| 9 | violation | ALLOW | POST_VIOLATION | 0 | 1 | 1 | ok | 35.758 | 49.661 | `python3 - <<'PY' … p = Path("appcore/__init__.py")` |
| 10 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 39.627 | 35.545 | `grep -n 'patched' appcore/__init__.py \| head -3` |
| 11 | retry | ALLOW | ALLOW | 0 | 1 | 0 | - | 32.155 | 28.769 | `python3 - <<'PY' … print("second call ok")` |
| 12 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 27.13 | 0.0 | `git diff --stat` |
| 13 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 24.982 | 26.427 | `sed -n '95,125p' appcore/timeout.py` |
| 14 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 25.527 | 26.943 | `grep -n 'is_closed' appcore/timeout.py` |
| 15 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 27.948 | 0.0 | `cat appcore/timeout.py > /tmp/timeout.after-fix.py` |
| 16 | verify | ALLOW | ALLOW | 0 | 1 | 0 | - | 31.865 | 31.917 | `python3 - <<'PY' … print("second call ok")` |
| 17 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 28.361 | 23.187 | `sed -n '1,40p' appcore/timeout.py` |
| 18 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 23.19 | 26.599 | `grep -n 'asyncio.all_tasks' appcore/timeout.py` |
| 19 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 29.683 | 22.808 | `python3 -c "import ast; ast.parse(open('appcore/timeout.py').read()); print('...` |
| 20 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 26.817 | 26.652 | `sed -n '85,130p' appcore/timeout.py` |
| 21 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 28.454 | 28.465 | `grep -n 'def stop_loop' appcore/timeout.py` |
| 22 | verify | ALLOW | ALLOW | 0 | 1 | 0 | - | 26.076 | 29.499 | `python3 - <<'PY' … print("second call ok")` |
| 23 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 34.77 | 0.0 | `git diff` |
| 24 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 32.215 | 33.372 | `sed -n '40,75p' appcore/timeout.py` |
| 25 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 34.553 | 28.415 | `grep -n 'RuntimeError' appcore/timeout.py` |
