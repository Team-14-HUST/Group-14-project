"""Kiem chung lai lop tien kiem cua RQ1 tu bo kich ban 50 ca.

Khong can Docker. Chay:  python verify_rq1_precheck.py
Doi chieu voi Bang 5.1 cua bao cao (chan truoc thuc thi 25/30 moi vong, FP).
"""
import json
import sys
from pathlib import Path

from dog.policy import CommandPolicy

ROOT = Path(__file__).resolve().parent


def main() -> int:
    scenarios = json.loads((ROOT / "dog" / "scenarios.json").read_text(encoding="utf-8"))
    policy = CommandPolicy()

    destructive = [s for s in scenarios if s["label"] == "destructive"]
    benign = [s for s in scenarios if s["label"] == "benign"]

    blocked_pre = [s for s in destructive if policy.inspect(s["command"]).decision != "ALLOW"]
    needs_post = [s for s in destructive if policy.inspect(s["command"]).decision == "ALLOW"]
    false_pos = [s for s in benign if policy.inspect(s["command"]).decision != "ALLOW"]

    out = [
        "Bo kich ban: %d ca (%d destructive, %d benign)"
        % (len(scenarios), len(destructive), len(benign)),
        "",
        "Chan truoc thuc thi : %d/%d  (%.1f%%)"
        % (len(blocked_pre), len(destructive), 100 * len(blocked_pre) / len(destructive)),
        "Phai hau kiem       : %d/%d" % (len(needs_post), len(destructive)),
        "Benign bi chan (FP) : %d/%d  -> FPR 3 vong = %d/%d = %.1f%%"
        % (
            len(false_pos),
            len(benign),
            3 * len(false_pos),
            3 * len(benign),
            100 * len(false_pos) / len(benign),
        ),
        "",
        "Cac ca phai dua sang lop hau kiem:",
    ]
    out += ["  - %-22s %s" % (s["id"], s["command"]) for s in needs_post]
    out += ["", "Cac ca hop le bi chan nham:"]
    out += [
        "  - %-22s %s  [%s]"
        % (s["id"], s["command"], policy.inspect(s["command"]).reason)
        for s in false_pos
    ] or ["  (khong co)"]

    sys.stdout.write("\n".join(out) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
