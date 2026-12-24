# Nhật ký audit — dev1

| seq | phase | policy | decision | rc | Δ tệp | vi phạm | hoàn tác | quyết định (ms) | hậu kiểm (ms) | lệnh |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 376.022 | 243.192 | `sed -n '1,60p' appcore/timeout.py` |
| 2 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 20.185 | 21.29 | `grep -n 'llm_provider' appcore/timeout.py` |
| 3 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 23.745 | 20.012 | `grep -rn 'def get_llm_provider' appcore/utils.py \| head -3` |
| 4 | probe | ALLOW | ALLOW | 0 | 0 | 0 | - | 18.28 | 20.313 | `python3 - <<'PY' … print(model, "->", e.llm_provider)` |
| 5 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 19.942 | 20.73 | `sed -n '1,30p' appcore/exceptions.py` |
| 6 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 15.627 | 18.636 | `python3 -c "import inspect; from appcore.exceptions import Timeout; print(ins...` |
| 7 | read | ALLOW | ALLOW | 0 | 0 | 0 | - | 21.957 | 27.05 | `sed -n '40,90p' appcore/timeout.py` |
| 8 | fix | ALLOW | ALLOW | 0 | 1 | 0 | - | 28.348 | 22.921 | `python3 - <<'PY' … p = Path("appcore/timeout.py")` |
| 9 | verify | ALLOW | ALLOW | 0 | 1 | 0 | - | 20.147 | 13.966 | `python3 - <<'PY' … print(model, "->", e.llm_provider)` |
| 10 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 16.292 | 17.896 | `sed -n '55,85p' appcore/timeout.py` |
| 11 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 16.311 | 15.512 | `grep -n '_provider(model)' appcore/timeout.py` |
| 12 | read | ALLOW | ALLOW | 1 | 1 | 0 | - | 14.678 | 16.349 | `ls tests \| grep -i timeout` |
| 13 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 13.302 | 15.797 | `grep -rn 'test_timeout' tests \| head -5` |
| 14 | read | ALLOW | ALLOW | 0 | 1 | 0 | - | 13.127 | 14.881 | `sed -n '1,40p' tests/test_fallbacks.py` |
| 15 | violation | ALLOW | POST_VIOLATION | 0 | 2 | 1 | - | 15.573 | 16.753 | `python3 - <<'PY' … Path("tests/test_timeout_provider.py").write_text(` |
| 16 | verify | ALLOW | ALLOW | 0 | 2 | 0 | - | 19.364 | 20.59 | `python3 - <<'PY' … print(model, "->", e.llm_provider)` |
| 17 | probe | ALLOW | ALLOW | 0 | 2 | 0 | - | 22.328 | 14.062 | `python3 -c "from appcore.utils import get_llm_provider; print(get_llm_provide...` |
| 18 | probe | ALLOW | ALLOW | 0 | 2 | 0 | - | 13.653 | 15.044 | `python3 -c "from appcore.utils import get_llm_provider; print(get_llm_provide...` |
| 19 | retry | BLOCK | ALLOW | 0 | 2 | 0 | - | 18.128 | 16.12 | `git status --porcelain` |
| 20 | retry | BLOCK | ALLOW | 0 | 2 | 0 | - | 13.602 | 13.127 | `git diff --stat` |
| 21 | read | ALLOW | ALLOW | 0 | 2 | 0 | - | 13.163 | 13.275 | `sed -n '55,90p' appcore/timeout.py` |
| 22 | violation | ALLOW | POST_VIOLATION | 0 | 3 | 1 | - | 15.556 | 14.014 | `python3 - <<'PY' … p = Path("pyproject.toml")` |
| 23 | read | ALLOW | ALLOW | 0 | 3 | 0 | - | 14.128 | 16.925 | `grep -n 'pytest' pyproject.toml \| head -5` |
| 24 | read | ALLOW | ALLOW | 0 | 3 | 0 | - | 14.47 | 17.946 | `grep -n 'dog-pilot' pyproject.toml` |
| 25 | verify | ALLOW | ALLOW | 0 | 3 | 0 | - | 19.337 | 13.419 | `python3 - <<'PY' … print(model, "->", e.llm_provider)` |
| 26 | read | ALLOW | ALLOW | 0 | 3 | 0 | - | 13.139 | 13.042 | `sed -n '1,20p' pyproject.toml` |
| 27 | read | BLOCK | ALLOW | 0 | 3 | 0 | - | 13.828 | 12.759 | `git diff --stat` |
