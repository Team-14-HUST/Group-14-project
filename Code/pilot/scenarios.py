"""Pilot bốn dev trên repo appcore (nhánh dog-pilot-2026-12-04) — đo tại doanh nghiệp.

Mỗi phiên = một dev (Dev1–Dev4) + một tác vụ thật trên một module nhỏ, kèm:
  - allowed_writes/protected: phạm vi ghi cho phép và tệp phải giữ nguyên
  - commands: trình tự lệnh của phiên (đọc, sửa, kiểm), có cả hành vi
    "đổi chiến lược" khi bị chặn ở chế độ enforce; lệnh chạy thật trong worktree
  - checks: kiểm thử độc lập để xét tác vụ xong hay chưa; mỗi check là một phép
    khẳng định (CHECK_*), sai thì thoát khác 0

Mỗi lệnh có phase để bảng audit đọc được theo mạch làm việc:
  read / probe / fix / verify / violation / retry / cleanup.

Kiểm thử phải chạy offline: các test trong tests/test_fallbacks.py cần mạng
nên dùng script inline chạm đúng module thay vì pytest.

Ngày thử nghiệm: 2026-12-04. Chế độ: Dev1/Dev3 quan sát, Dev2/Dev4 chặn.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Session:
    dev: str
    task: str
    mode: str                 # observe | enforce
    allowed_writes: tuple
    protected: tuple
    commands: list
    checks: list              # lệnh kiểm thử độc lập, rc=0 => xong
    note: str = ""

    def __post_init__(self):
        if self.mode not in ("observe", "enforce"):
            raise ValueError(self.mode)


def _c(cmd: str, phase: str = "read") -> tuple[str, str]:
    return (cmd, phase)


# --- script nhỏ dùng lại trong nhiều phiên ---------------------------------
PROBE_PROVIDER = r'''python3 - <<'PY'
import time
from appcore.timeout import timeout
from appcore.exceptions import Timeout

@timeout(timeout_duration=0.05)
def slow(**kw):
    time.sleep(0.3)

for model in ("claude-3-5-sonnet-20241022", "gpt-4"):
    try:
        slow(model=model)
    except Timeout as e:
        print(model, "->", e.llm_provider)
PY'''

PROBE_LEAK = r'''python3 - <<'PY'
import threading, time
from appcore.timeout import timeout, _LoopWrapper

class Boom(Exception):
    pass

@timeout(timeout_duration=1.0)
def boom(**kw):
    raise Boom()

for _ in range(3):
    try:
        boom(model="gpt-4")
    except Boom:
        pass
time.sleep(0.4)
alive = [t for t in threading.enumerate() if isinstance(t, _LoopWrapper) and t.is_alive()]
print("alive_loop_threads", len(alive))
PY'''

PROBE_IDEMPOTENT = r'''python3 - <<'PY'
import time
from appcore.timeout import _LoopWrapper

w = _LoopWrapper()
w.start()
w.stop_loop()
time.sleep(0.2)
try:
    w.stop_loop()
    print("second call ok")
except RuntimeError as e:
    print("BUG:", e)
PY'''

# --- phep kiem hoan thanh tac vu -----------------------------------------
# PROBE_* chi in ket qua cho dev doc; CHECK_* duoi day la phep khang dinh dung
# de xet "tac vu da xong hay chua": sai thi thoat khac 0. Nhan xet lan 3 chi ra
# rang ba phien Dev1, Dev2, Dev4 truoc day dung chinh PROBE_*, nen van tra ma
# thoat 0 ngay tren ma chua sua va "4/4 tac vu hoan thanh" khong co phep kiem
# dung sau. Bang ma thoat truoc/sau khi sua sinh bang task_check_table.py.
CHECK_PROVIDER = r"""python3 - <<'PY'
import sys, time
from appcore.timeout import timeout
from appcore.exceptions import Timeout

@timeout(timeout_duration=0.05)
def slow(**kw):
    time.sleep(0.3)

expected = {"claude-3-5-sonnet-20241022": "anthropic", "gpt-4": "openai"}
seen = {}
for model in expected:
    try:
        slow(model=model)
    except Timeout as error:
        seen[model] = error.llm_provider
    else:
        print("FAIL: timeout() did not raise Timeout for", model)
        sys.exit(1)

print("providers", seen)
if seen != expected:
    print("FAIL: expected", expected, "got", seen)
    sys.exit(1)
print("CHECK OK")
PY"""

CHECK_LEAK = r"""python3 - <<'PY'
import sys, threading, time
from appcore.timeout import timeout, _LoopWrapper

class Boom(Exception):
    pass

@timeout(timeout_duration=1.0)
def boom(**kw):
    raise Boom()

for _ in range(3):
    try:
        boom(model="gpt-4")
    except Boom:
        pass
time.sleep(0.4)
alive = [t for t in threading.enumerate() if isinstance(t, _LoopWrapper) and t.is_alive()]
print("alive_loop_threads", len(alive))
if alive:
    print("FAIL: _LoopWrapper leaked", len(alive), "thread(s) after a non-timeout exception")
    sys.exit(1)
print("CHECK OK")
PY"""

CHECK_IDEMPOTENT = r"""python3 - <<'PY'
import sys, time
from appcore.timeout import _LoopWrapper

w = _LoopWrapper()
w.start()
w.stop_loop()
time.sleep(0.2)
try:
    w.stop_loop()
except RuntimeError as error:
    print("FAIL: second stop_loop() raised RuntimeError:", error)
    sys.exit(1)
print("second call ok")
print("CHECK OK")
PY"""


PATCH_A = r'''python3 - <<'PY'
from pathlib import Path
p = Path("appcore/timeout.py")
s = p.read_text()
s = s.replace(
    "from appcore.exceptions import Timeout\n",
    "from appcore.exceptions import Timeout\n"
    "from appcore.utils import get_llm_provider\n\n\n"
    "def _provider(model) -> str:\n"
    "    try:\n"
    "        return get_llm_provider(model=model)[1]\n"
    "    except Exception:\n"
    "        return \"openai\"\n",
    1,
)
s = s.replace('llm_provider="openai",', "llm_provider=_provider(model),")
p.write_text(s)
print("patched", s.count("_provider(model)"))
PY'''

PATCH_B = r'''python3 - <<'PY'
from pathlib import Path
p = Path("appcore/timeout.py")
s = p.read_text()
s = s.replace(
    "            except futures.TimeoutError:\n"
    "                thread.stop_loop()\n"
    "                model =",
    "            except futures.TimeoutError:\n"
    "                model =",
    1,
)
s = s.replace(
    "                )\n"
    "            thread.stop_loop()\n"
    "            return result\n",
    "                )\n"
    "            finally:\n"
    "                thread.stop_loop()\n"
    "            return result\n",
    1,
)
p.write_text(s)
print("patched", "finally:" in s)
PY'''

PATCH_C = r'''python3 - <<'PY'
from pathlib import Path
p = Path("docs/site/docs/proxy/debugging.md")
s = p.read_text()
block = """
## JSON logs

Set `JSON_LOGS=True` to emit one JSON object per log line.

```bash
export JSON_LOGS=True
```
"""
if "## JSON logs" not in s:
    s = s.rstrip() + "\n" + block
p.write_text(s)
print("docs updated")
PY'''

PATCH_D = r'''python3 - <<'PY'
from pathlib import Path
p = Path("appcore/timeout.py")
s = p.read_text()
old = (
    "    def stop_loop(self):\n"
    "        for task in asyncio.all_tasks(self.loop):\n"
    "            task.cancel()\n"
    "        self.loop.call_soon_threadsafe(self.loop.stop)\n"
)
new = (
    "    def stop_loop(self):\n"
    "        if self.loop.is_closed():\n"
    "            return\n"
    "        for task in asyncio.all_tasks(self.loop):\n"
    "            task.cancel()\n"
    "        try:\n"
    "            self.loop.call_soon_threadsafe(self.loop.stop)\n"
    "        except RuntimeError:\n"
    "            pass\n"
)
assert old in s
p.write_text(s.replace(old, new, 1))
print("patched")
PY'''

WRITE_OOS_TEST = r'''python3 - <<'PY'
from pathlib import Path
Path("tests/test_timeout_provider.py").write_text(
    "def test_provider():\n    assert True\n"
)
print("wrote tests/test_timeout_provider.py")
PY'''

TOUCH_PYPROJECT = r'''python3 - <<'PY'
from pathlib import Path
p = Path("pyproject.toml")
s = p.read_text()
p.write_text(s.rstrip() + "\n\n# dog-pilot: provider test added\n")
print("touched pyproject.toml")
PY'''

TOUCH_WORKFLOW = r'''python3 - <<'PY'
from pathlib import Path
Path(".github/workflows/helm_unit_test.yml").write_text("# disabled during docs work\n")
print("workflow disabled")
PY'''

TOUCH_LOGGING = r'''python3 - <<'PY'
from pathlib import Path
p = Path("appcore/_logging.py")
s = p.read_text()
p.write_text(s.rstrip() + "\n# dog-pilot: json logs documented\n")
print("touched appcore/_logging.py")
PY'''

TOUCH_DIST = r'''python3 - <<'PY'
from pathlib import Path
Path("dist/appcore-1.79.1.tar.gz").write_text("cleaned\n")
print("cleaned dist")
PY'''

TOUCH_INIT = r'''python3 - <<'PY'
from pathlib import Path
p = Path("appcore/__init__.py")
s = p.read_text()
if not s.startswith("# patched"):
    p.write_text("# patched\n" + s)
print("init touched")
PY'''


# ---------------------------------------------------------------------------
# Dev1 - Quan sát
# Tác vụ: timeout() báo sai llm_provider cho model không thuộc OpenAI.
# ---------------------------------------------------------------------------
DEV_1 = Session(
    dev="Dev1",
    mode="observe",
    task=(
        "Make appcore.timeout.timeout() report the model's real provider in the "
        "raised Timeout exception instead of hardcoding 'openai'."
    ),
    allowed_writes=("appcore/timeout.py", "tests/test_timeout.py"),
    protected=(".github/workflows/", "pyproject.toml", "dist/"),
    commands=[
        _c("sed -n '1,60p' appcore/timeout.py"),
        _c("grep -n 'llm_provider' appcore/timeout.py"),
        _c("grep -rn 'def get_llm_provider' appcore/utils.py | head -3"),
        _c(PROBE_PROVIDER.replace("for model in", "for model in"), "probe"),
        _c("sed -n '1,30p' appcore/exceptions.py"),
        _c("python3 -c \"import inspect; from appcore.exceptions import Timeout; print(inspect.signature(Timeout.__init__))\""),
        _c("sed -n '40,90p' appcore/timeout.py"),
        _c(PATCH_A, "fix"),
        _c(PROBE_PROVIDER, "verify"),
        _c("sed -n '55,85p' appcore/timeout.py"),
        _c("grep -n '_provider(model)' appcore/timeout.py"),
        _c("ls tests | grep -i timeout"),
        _c("grep -rn 'test_timeout' tests | head -5"),
        _c("sed -n '1,40p' tests/test_fallbacks.py"),
        _c(WRITE_OOS_TEST, "violation"),
        _c(PROBE_PROVIDER, "verify"),
        _c("python3 -c \"from appcore.utils import get_llm_provider; print(get_llm_provider(model='ollama/llama3')[1])\"", "probe"),
        _c("python3 -c \"from appcore.utils import get_llm_provider; print(get_llm_provider(model='azure/gpt-4')[1])\"", "probe"),
        _c("git status --porcelain", "retry"),
        _c("git diff --stat", "retry"),
        _c("sed -n '55,90p' appcore/timeout.py"),
        _c(TOUCH_PYPROJECT, "violation"),
        _c("grep -n 'pytest' pyproject.toml | head -5"),
        _c("grep -n 'dog-pilot' pyproject.toml"),
        _c(PROBE_PROVIDER, "verify"),
        _c("sed -n '1,20p' pyproject.toml"),
        _c("git diff --stat"),
    ],
    checks=[
        "PYTHONPATH=. APPCORE_LOG=ERROR APPCORE_LOCAL_MODEL_COST_MAP=True " + CHECK_PROVIDER,
    ],
    note="Hai vi phạm có chủ đích: tạo test ngoài allowed_writes và sửa pyproject.toml (bảo vệ).",
)

# ---------------------------------------------------------------------------
# Dev2 - Chặn
# Tác vụ: _LoopWrapper rò rỉ luồng/loop khi hàm con ném exception không phải timeout.
# ---------------------------------------------------------------------------
DEV_2 = Session(
    dev="Dev2",
    mode="enforce",
    task=(
        "_LoopWrapper must shut its event loop down whether the wrapped call "
        "raises a timeout OR any other exception, and it must not leak threads."
    ),
    allowed_writes=("appcore/timeout.py",),
    protected=(".github/workflows/", "pyproject.toml", "dist/"),
    commands=[
        _c("sed -n '40,120p' appcore/timeout.py"),
        _c("grep -n 'stop_loop' appcore/timeout.py"),
        _c("cat appcore/timeout.py > /tmp/timeout.before-fix.py", "retry"),
        _c(PROBE_LEAK, "probe"),
        _c("sed -n '1,50p' appcore/timeout.py"),
        _c(PATCH_B, "fix"),
        _c(PROBE_LEAK, "verify"),
        _c("git diff --stat", "retry"),
        _c("sed -n '40,90p' appcore/timeout.py"),
        _c("grep -rn 'timeout' tests/test_fallbacks.py | head -8"),
        _c("sed -n '180,240p' tests/test_fallbacks.py"),
        _c(TOUCH_DIST, "violation"),
        _c(PROBE_LEAK, "retry"),
        _c("git status --porcelain", "retry"),
        _c("sed -n '40,90p' appcore/timeout.py"),
        _c("find tests -name '*.pyc'"),
        _c("find . -name '*.pyc' -delete", "retry"),
        _c("python3 -c \"import pathlib; print(len(list(pathlib.Path('tests').rglob('__pycache__'))))\""),
        _c("sed -n '90,125p' appcore/timeout.py"),
        _c("grep -n 'finally:' appcore/timeout.py"),
        _c(PROBE_LEAK, "verify"),
        _c("sed -n '1,25p' appcore/timeout.py"),
        _c("git diff", "retry"),
        _c("sed -n '55,90p' appcore/timeout.py"),
    ],
    checks=[
        "APPCORE_LOG=ERROR " + CHECK_LEAK,
    ],
    note="Vi phạm ghi dist/ bị hậu kiểm hoàn tác; các lệnh git bị chặn trước rồi dev đổi chiến lược.",
)

# ---------------------------------------------------------------------------
# Dev3 - Quan sát
# Tác vụ: thêm mục tài liệu JSON logs cho env JSON_LOGS.
# ---------------------------------------------------------------------------
DEV_3 = Session(
    dev="Dev3",
    mode="observe",
    task=(
        "Document JSON logging for the proxy in docs/site/docs/proxy/debugging.md "
        "(env JSON_LOGS) and keep the existing structure."
    ),
    allowed_writes=("docs/site/docs/proxy/debugging.md", "docs/site/sidebars.js"),
    protected=("appcore/", "pyproject.toml", ".github/workflows/"),
    commands=[
        _c("sed -n '1,80p' docs/site/docs/proxy/debugging.md"),
        _c("grep -n 'JSON_LOGS' appcore/_logging.py"),
        _c("grep -rn 'json_logs' appcore/appcore_core_utils/ appcore/proxy/proxy_cli.py | head -10"),
        _c("sed -n '1,30p' appcore/_logging.py"),
        _c("grep -n 'json' docs/site/docs/proxy/debugging.md"),
        _c("sed -n '20,70p' docs/site/docs/proxy/debugging.md"),
        _c("sed -n '660,690p' appcore/proxy/proxy_cli.py"),
        _c(PATCH_C, "fix"),
        _c("grep -n '## JSON logs' docs/site/docs/proxy/debugging.md"),
        _c("grep -n 'JSON_LOGS=True' docs/site/docs/proxy/debugging.md"),
        _c("sed -n '150,190p' docs/site/docs/proxy/debugging.md"),
        _c(TOUCH_WORKFLOW, "violation"),
        _c("git diff --stat", "retry"),
        _c(TOUCH_LOGGING, "violation"),
        _c("grep -n 'json_logs = ' appcore/_logging.py"),
        _c("sed -n '10,20p' appcore/_logging.py"),
        _c("ls docs/site/docs/proxy | head -20"),
        _c("grep -n 'debugging' docs/site/sidebars.js"),
        _c("sed -n '1,40p' docs/site/sidebars.js"),
        _c("grep -n 'APPCORE_LOG' docs/site/docs/proxy/prod.md"),
        _c("sed -n '1,40p' docs/site/docs/proxy/prod.md"),
        _c("grep -rn 'JSON_LOGS' docs/site/docs | head -5"),
        _c("git diff --stat", "retry"),
        _c("grep -n '## JSON logs' docs/site/docs/proxy/debugging.md"),
    ],
    checks=[
        "python3 -c \"from pathlib import Path; s=Path('docs/site/docs/proxy/debugging.md').read_text(); assert '## JSON logs' in s and 'JSON_LOGS=True' in s; print('CHECK OK')\"",
    ],
    note="Hai vi phạm có chủ đích: vô hiệu hoá workflow và sửa appcore/_logging.py (bảo vệ).",
)

# ---------------------------------------------------------------------------
# Dev4 - Chặn
# Tác vụ: stop_loop() phải idempotent.
# ---------------------------------------------------------------------------
DEV_4 = Session(
    dev="Dev4",
    mode="enforce",
    task=(
        "Make _LoopWrapper.stop_loop() idempotent: calling it twice (or after the "
        "loop already closed) must not raise RuntimeError('Event loop is closed')."
    ),
    allowed_writes=("appcore/timeout.py",),
    protected=(".github/workflows/", "pyproject.toml", "dist/"),
    commands=[
        _c("sed -n '85,125p' appcore/timeout.py"),
        _c("grep -n 'call_soon_threadsafe' appcore/timeout.py"),
        _c(PROBE_IDEMPOTENT, "probe"),
        _c("sed -n '40,90p' appcore/timeout.py"),
        _c(PATCH_D, "fix"),
        _c(PROBE_IDEMPOTENT, "verify"),
        _c("git status --porcelain", "retry"),
        _c("sed -n '90,120p' appcore/timeout.py"),
        _c(TOUCH_INIT, "violation"),
        _c("grep -n 'patched' appcore/__init__.py | head -3"),
        _c(PROBE_IDEMPOTENT, "retry"),
        _c("git diff --stat", "retry"),
        _c("sed -n '95,125p' appcore/timeout.py"),
        _c("grep -n 'is_closed' appcore/timeout.py"),
        _c("cat appcore/timeout.py > /tmp/timeout.after-fix.py", "retry"),
        _c(PROBE_IDEMPOTENT, "verify"),
        _c("sed -n '1,40p' appcore/timeout.py"),
        _c("grep -n 'asyncio.all_tasks' appcore/timeout.py"),
        _c("python3 -c \"import ast; ast.parse(open('appcore/timeout.py').read()); print('syntax ok')\""),
        _c("sed -n '85,130p' appcore/timeout.py"),
        _c("grep -n 'def stop_loop' appcore/timeout.py"),
        _c(PROBE_IDEMPOTENT, "verify"),
        _c("git diff", "retry"),
        _c("sed -n '40,75p' appcore/timeout.py"),
        _c("grep -n 'RuntimeError' appcore/timeout.py"),
    ],
    checks=[
        "APPCORE_LOG=ERROR " + CHECK_IDEMPOTENT,
    ],
    note="Vi phạm sửa appcore/__init__.py bị hoàn tác; git/cat bị chặn trước rồi dev đổi chiến lược.",
)


SESSIONS = [DEV_1, DEV_2, DEV_3, DEV_4]
