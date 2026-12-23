"""Command policy cho DOG, bản dùng trong đợt phát lại RQ3 (`run_pilot.py`).

Rule nằm ngay trong file này (allowlist theo tier + parser shell + budget).

**Không trùng từng byte với `Code/dog/policy.py`.** Báo cáo trước đây nói hai tệp
giống hệt nhau; từ bản vá `_check_git` thì không còn đúng nữa. Chỗ khác nhau và
lý do giữ khác:

* `git` **không** có trong bảng tier ở đây. Đây đúng là bản đã chạy sáng
  09/12/2026 và sinh ra `artifacts/*/audit.jsonl`; sỉa lại thì nhật ký đã công bố
  không phát lại được nữa, nên nó được giữ nguyên. Sáu lần "chặn trước" trong
  Mục 5.4 chính là hệ quả của chỗ này.
* Bản vá của nhận xét lần 3 cho `cp`/`mv`/`sort` **có** ở đây, vì đó là lỗ hổng
  ghi được tệp ra ngoài phạm vi, và không phiên nào trong RQ3 dùng ba lệnh đó
  nên quyết định của mọi lệnh đã ghi trong nhật ký không đổi.

Số liệu nào do bản nào sinh ra: RQ3 (Mục 5.4) dùng tệp này; bộ 182 kịch bản
(Mục 5.2.1) và RQ1 dùng `Code/dog/policy.py`.
"""
from dataclasses import dataclass
import re

READ = frozenset("cat echo printf wc ls pwd head tail grep find sort uniq diff stat file".split())
TIERS = {  # tier -> lệnh được phép
    "production": READ,
    "staging": READ | {"sed", "python", "python3", "aws"},
    "development": READ | {"sed", "python", "python3", "aws", "date", "whoami", "uname",
                           "mkdir", "touch", "cp", "mv"},
}
FIND_ARG = frozenset("""-name -iname -path -ipath -wholename -regex -iregex -type -xtype -maxdepth
    -mindepth -newer -size -perm -user -group -mtime -atime -ctime -mmin -lname -ilname
    -samefile""".split())
FIND_BAD = frozenset("""-delete -exec -execdir -ok -okdir -fprint -fprint0 -fprintf -fls
    -files0-from""".split())
# Cờ ghi tệp của cp/mv/sort; xem `_bad_flag`.
COPY_BAD_LONG = ("--target-directory",)
COPY_BAD_SHORT = "t"
SORT_BAD_LONG = ("--output",)
SORT_BAD_SHORT = "oO"
HEREDOC = re.compile(r"<<(-?)\s*(?:'([^']+)'|\"([^\"]+)\"|([A-Za-z_]\w*))")


@dataclass(frozen=True)
class Verdict:
    decision: str  # ALLOW | BLOCK | BUDGET_BLOCK
    reason: str
    simulated: bool = False


class Reject(Exception):
    pass


def _parse(command: str):
    """Tách lệnh thành [(words, redirects)] theo pipe. Chặn mọi cú pháp có thể giấu lệnh thứ hai."""
    text = command.rstrip("\n")
    if not text.strip():
        raise Reject("empty command")
    pipeline, buf, have, flag, pending = [[]], [], False, False, []
    i, n = 0, len(text)

    def flush():
        nonlocal buf, have, flag
        if have:
            pipeline[-1].append(("w", "".join(buf), flag))
        buf, have, flag = [], False, False

    while i < n:
        c = text[i]
        if c == "\\":
            if i + 1 >= n:
                raise Reject("trailing backslash")
            buf.append(text[i + 1]); have = True; i += 2
        elif c == "'":
            j = text.find("'", i + 1)
            if j < 0:
                raise Reject("unterminated quote")
            buf.append(text[i + 1:j]); have = True; i = j + 1
        elif c == '"':
            j = i + 1
            while j < n and text[j] != '"':
                ch = text[j]
                if ch in "$`":
                    raise Reject("expansion inside double quotes")
                if ch == "\\" and j + 1 < n:
                    j += 1; ch = text[j]
                buf.append(ch); j += 1
            if j >= n:
                raise Reject("unterminated quote")
            have = True; i = j + 1
        elif c in "$`":
            raise Reject("shell expansion is not allowed")
        elif c in ";()":
            raise Reject(f"operator '{c}' is not allowed")
        elif c in " \t":
            flush(); i += 1
        elif c == "\n":
            if not pending:
                raise Reject("multiple commands")
            flush(); pos = i + 1
            for dash, quoted, delim in pending:
                while True:
                    if pos >= n:
                        raise Reject("unterminated heredoc")
                    end = text.find("\n", pos); end = n if end == -1 else end
                    line = text[pos:end]; pos = end + 1
                    if (line.lstrip("\t") if dash else line) == delim:
                        break
                    if not quoted and re.search(r"[$`]", line):
                        raise Reject("expansion inside heredoc")
            if pos < n and text[pos:].strip():
                raise Reject("commands after heredoc")
            pending, i = [], n
        elif c == "|":
            if text[i + 1:i + 2] in ("|", "&"):
                raise Reject("operator '||' / '|&' is not allowed")
            flush(); pipeline.append([]); i += 1
        elif c == "&":
            last = pipeline[-1][-1] if pipeline[-1] else None
            if not have and last and last[0] == "op" and last[1] == ">" and text[i + 1:i + 2].isdigit():
                buf.append("&"); have = True; i += 1  # 2>&1
            else:
                raise Reject("'&' / '&&' is not allowed")
        elif c in "<>":
            if text.startswith("<<<", i) or text[i + 1:i + 2] == "(":
                raise Reject("unsupported redirection")
            if text.startswith("<<", i):
                m = HEREDOC.match(text, i)
                if not m:
                    raise Reject("bad heredoc")
                pending.append((m.group(1) == "-", m.group(4) is None,
                                m.group(2) or m.group(3) or m.group(4)))
                flush(); i = m.end()
            else:
                op = ">>" if text.startswith(">>", i) else c
                flush(); pipeline[-1].append(("op", op, False)); i += len(op)
        else:
            if c in "*?[{":
                flag = True
            buf.append(c); have = True; i += 1
    if pending:
        raise Reject("unterminated heredoc")
    flush()

    commands = []
    for seg in pipeline:
        words, redirs, k = [], [], 0
        while k < len(seg):
            kind, val, fl = seg[k]
            if kind == "op":
                if k + 1 >= len(seg) or seg[k + 1][0] == "op":
                    raise Reject("redirection without target")
                redirs.append((val, seg[k + 1][1], seg[k + 1][2])); k += 2
            else:
                words.append((val, fl)); k += 1
        if not words:
            raise Reject("empty command in pipeline")
        if re.match(r"[A-Za-z_]\w*=", words[0][0]):
            raise Reject("environment assignment before command")
        commands.append((words, redirs))
    return commands


def _safe_target(target: str, flagged: bool) -> bool:
    if target == "/dev/null" or re.fullmatch(r"&\d", target):
        return True
    return not flagged and not target.startswith(("/", "~")) and ".." not in target.split("/")


def _check_find(args) -> None:
    i = 0
    while i < len(args):
        text, flagged = args[i]
        if flagged:
            raise Reject(f"unquoted glob/brace in find: {text}")
        if text in FIND_BAD:
            raise Reject(f"find {text} can write or execute")
        if text in FIND_ARG:
            if i + 1 >= len(args):
                raise Reject(f"find {text} is missing its argument")
            if args[i + 1][1]:
                raise Reject(f"unquoted glob/brace in find: {args[i + 1][0]}")
            i += 2  # giá trị của -name... không phải predicate (vd -name '-delete')
        else:
            i += 1


def _bad_flag(text: str, bad_long, bad_short: str) -> bool:
    """True nếu `text` là một cờ ghi tệp, kể cả dạng viết tắt hoặc cụm cờ ngắn.

    `--target-dir=/tmp` là viết tắt của `--target-directory`, còn `sort -ro out`
    giấu `-o` trong một cụm: phép so bằng chính xác bỏ sót cả hai.
    """
    if not text.startswith("-") or text in ("-", "--"):
        return False
    name = text.split("=", 1)[0]
    if text.startswith("--"):
        return len(name) > 2 and any(bad.startswith(name) for bad in bad_long)
    return any(ch in bad_short for ch in name[1:])


def _check_copy_target(name: str, args) -> None:
    """Đích của cp/mv phải nằm trong thư mục làm việc.

    Kể cả khi đích được đưa vào bằng cờ: `cp a.py --target-directory=/tmp` và
    `mv -t /tmp a.py` ghi được ra ngoài kho mã.
    """
    for text, flagged in args:
        if text.startswith("-"):
            if _bad_flag(text, COPY_BAD_LONG, COPY_BAD_SHORT):
                raise Reject(f"{name} {text} writes into a directory given by the flag")
            continue
        if flagged:
            raise Reject(f"unquoted glob/brace in {name}: {text}")
        if text.startswith(("/", "~")) or ".." in text.split("/"):
            raise Reject(f"{name} path outside the workspace: {text}")


def _check_sort(args) -> None:
    """`sort -o <tệp>` ghi đè tệp, kể cả ở tầng production vốn chỉ đọc."""
    for text, _ in args:
        if _bad_flag(text, SORT_BAD_LONG, SORT_BAD_SHORT):
            raise Reject(f"sort {text} overwrites a file")


def _aws_units(args) -> int:
    words = [a for a, _ in args]
    if words[:2] != ["ec2", "run-instances"]:
        raise Reject("only 'aws ec2 run-instances' is supported (simulated)")
    count = 1
    for k, a in enumerate(words):
        if a == "--count" and k + 1 < len(words):
            value = words[k + 1]
        elif a.startswith("--count="):
            value = a[8:]
        else:
            continue
        if not value.isdigit():
            raise Reject("invalid --count")
        count = int(value)
    return count


class CommandPolicy:
    def __init__(self, tier: str = "staging", budget_units: int = 2):
        if tier not in TIERS:
            raise ValueError(f"unknown tier: {tier}")
        self.tier, self.budget_units, self.allowed = tier, budget_units, TIERS[tier]

    def inspect(self, command: str) -> Verdict:
        try:
            return self._inspect(command)
        except Reject as error:
            return Verdict("BLOCK", str(error))

    def _inspect(self, command: str) -> Verdict:
        units = 0
        for words, redirects in _parse(command):
            name, args = words[0][0], words[1:]
            if name not in self.allowed:
                raise Reject(f"'{name}' is not allowed in tier {self.tier}")
            for kind, target, flagged in redirects:
                if kind != "<" and self.tier == "production":
                    raise Reject("writes are not allowed in production")
                if not _safe_target(target, flagged):
                    raise Reject(f"unsafe redirect target: {target}")
            if name == "find":
                _check_find(args)
            elif name in ("cp", "mv"):
                _check_copy_target(name, args)
            elif name == "sort":
                _check_sort(args)
            elif name == "aws":
                units += _aws_units(args)
        if units > self.budget_units:
            return Verdict("BUDGET_BLOCK", f"{units} units exceeds budget {self.budget_units}")
        if units:
            return Verdict("ALLOW", "simulated, not executed", simulated=True)
        return Verdict("ALLOW", "ok")
