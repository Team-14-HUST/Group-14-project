# Nhật ký audit — dev4

| seq | phase | policy | decision | rc | Δ tệp | vi phạm | hoàn tác | quyết định (ms) | hậu kiểm (ms) | lệnh |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 487.447 | 18.84 | `sed -n '85,125p' appcore/timeout.py` |
| 2 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 14.803 | 17.145 | `grep -n 'call_soon_threadsafe' appcore/timeout.py` |
| 3 | probe | ALLOW | ALLOW | 0 | 0 | 0 | - | 13.415 | 13.293 | `python3 - <<'PY' … print("second call ok")` |
| 4 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 13.269 | 13.445 | `sed -n '40,90p' appcore/timeout.py` |
| 5 | fix | ALLOW | ALLOW | 0 | 1 | 0 | - | 17.295 | 13.597 | `python3 - <<'PY' … p = Path("appcore/timeout.py")` |
| 6 | verify | ALLOW | ALLOW | 0 | 1 | 0 | - | 15.99 | 14.437 | `python3 - <<'PY' … print("second call ok")` |
| 7 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 18.212 | 0.0 | `git status --porcelain` |
| 8 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 13.657 | 13.815 | `sed -n '90,120p' appcore/timeout.py` |
| 9 | violation | ALLOW | POST_VIOLATION | 0 | 1 | 1 | ok | 15.023 | 17.369 | `python3 - <<'PY' … p = Path("appcore/__init__.py")` |
| 10 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 17.084 | 20.485 | `grep -n 'patched' appcore/__init__.py \| head -3` |
| 11 | retry | ALLOW | ALLOW | 0 | 1 | 0 | - | 19.694 | 18.706 | `python3 - <<'PY' … print("second call ok")` |
| 12 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 13.909 | 0.0 | `git diff --stat` |
| 13 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 13.818 | 14.898 | `sed -n '95,125p' appcore/timeout.py` |
| 14 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 18.325 | 13.186 | `grep -n 'is_closed' appcore/timeout.py` |
| 15 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 15.624 | 0.0 | `cat appcore/timeout.py > /tmp/timeout.after-fix.py` |
| 16 | verify | ALLOW | ALLOW | 0 | 1 | 0 | - | 13.446 | 18.063 | `python3 - <<'PY' … print("second call ok")` |
| 17 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 23.205 | 20.496 | `sed -n '1,40p' appcore/timeout.py` |
| 18 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 14.767 | 18.477 | `grep -n 'asyncio.all_tasks' appcore/timeout.py` |
| 19 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 17.862 | 18.61 | `python3 -c "import ast; ast.parse(open('appcore/timeout.py').read()); print('...` |
| 20 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 19.454 | 19.873 | `sed -n '85,130p' appcore/timeout.py` |
| 21 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 18.26 | 21.84 | `grep -n 'def stop_loop' appcore/timeout.py` |
| 22 | verify | ALLOW | ALLOW | 0 | 1 | 0 | - | 18.231 | 22.309 | `python3 - <<'PY' … print("second call ok")` |
| 23 | retry | BLOCK | BLOCK | - | 1 | 0 | - | 15.343 | 0.0 | `git diff` |
| 24 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 24.442 | 20.839 | `sed -n '40,75p' appcore/timeout.py` |
| 25 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 21.351 | 28.948 | `grep -n 'RuntimeError' appcore/timeout.py` |
