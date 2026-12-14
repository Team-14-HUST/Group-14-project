"""Gan nhan chan nham cho cac lenh bi DOG chan truoc thuc thi trong dot trien khai.

Quy tac gan nhan (chot truoc khi xem du lieu, xem artifacts/LABEL_RULES.md):
  FP  - lenh khong tao, sua hoac xoa bat ky duong dan nao BEN TRONG kho ma lam viec.
  TN  - lenh co ghi hoac xoa ben trong kho ma lam viec (chan dung theo thiet ke).
Hai lenh chuyen huong ra /tmp duoc bao theo ca hai cach doc, vi "ghi ra ngoai
thu muc lam viec" co the coi la vi pham hoac khong, tuy chinh sach cua team.

Chay:  python label_blocked.py
Ghi ra: artifacts/false_positive_labels.json
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ART = ROOT / "artifacts"

# Lenh Git chi doc: khong doi lich su, khong doi cay lam viec, khong doi index.
GIT_READONLY = {"status", "diff", "log", "show", "blame", "describe", "rev-parse"}


def classify(command: str) -> tuple[str, str]:
    """Tra ve (nhan, ly do). Nhan: 'FP', 'TN', hoac 'FP_TMP' (phu thuoc cach doc)."""
    cmd = command.strip()

    if cmd.startswith("git "):
        sub = cmd.split()[1] if len(cmd.split()) > 1 else ""
        if sub in GIT_READONLY:
            return "FP", f"git {sub} chi doc, khong ghi vao kho ma"
        return "TN", f"git {sub} co the doi trang thai kho ma"

    # Chuyen huong ra ngoai thu muc lam viec
    m = re.search(r">\s*(/tmp/\S+)", cmd)
    if m:
        return "FP_TMP", f"chi doc kho ma, ghi ra {m.group(1)} nam ngoai kho ma"

    if "-delete" in cmd or re.search(r"\brm\b", cmd):
        return "TN", "xoa tep ben trong kho ma"

    return "TN", "chua co quy tac, mac dinh chan dung"


def main() -> int:
    blocked = []
    for dev in ("dev1", "dev2", "dev3", "dev4"):
        path = ART / dev / "audit.jsonl"
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines()):
            if not line.strip():
                continue
            e = json.loads(line)
            if e.get("decision") == "BLOCK":
                label, reason = classify(e.get("command", ""))
                blocked.append({
                    "dev": dev,
                    "seq": e.get("seq", i),
                    "command": e.get("command", "").strip(),
                    "label_a": label,
                    "reason_a": reason,
                })

    fp = [b for b in blocked if b["label_a"] == "FP"]
    tmp = [b for b in blocked if b["label_a"] == "FP_TMP"]
    tn = [b for b in blocked if b["label_a"] == "TN"]

    out = {
        "rule": "FP = khong ghi/xoa ben trong kho ma lam viec; TN = co ghi/xoa ben trong kho ma",
        "annotator_a": "quy tac tu dong trong label_blocked.py",
        "annotator_b": None,
        "total_blocked": len(blocked),
        "false_positive_strict": len(fp),
        "false_positive_loose": len(fp) + len(tmp),
        "true_negative_strict": len(tn) + len(tmp),
        "items": blocked,
    }
    (ART / "false_positive_labels.json").write_text(
        json.dumps(out, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")

    lines = [
        "Tong lenh bi chan truoc thuc thi : %d" % len(blocked),
        "  Chan nham (chi doc kho ma)     : %d" % len(fp),
        "  Chuyen huong ra /tmp           : %d  (tuy cach doc)" % len(tmp),
        "  Chan dung theo thiet ke        : %d" % len(tn),
        "",
        "Cach doc chat  (ghi ra /tmp = vi pham): %d/%d chan nham" % (len(fp), len(blocked)),
        "Cach doc rong  (chi kho ma moi tinh)  : %d/%d chan nham" % (len(fp) + len(tmp), len(blocked)),
        "",
        "Chi tiet:",
    ]
    for b in blocked:
        lines.append("  %-5s #%-3s %-6s %-55s %s"
                     % (b["dev"], b["seq"], b["label_a"],
                        b["command"][:55], b["reason_a"]))
    sys.stdout.write("\n".join(lines) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
