#!/usr/bin/env python3
"""Kịch bản chạy thử 1 — Lọc lệnh: trường hợp thường, biên và không xử lý được.

Đọc một tệp văn bản, mỗi dòng một lệnh Bash, rồi in quyết định của DOG cho
từng lệnh. Không thực thi lệnh nào.

    cd Code/examples
    python example1_check_commands.py input_commands.txt

Mã thoát: 0 nếu mọi quyết định khớp cột "kỳ vọng" trong tệp đầu vào, 1 nếu lệch.
Xem USAGE.md mục 4.1 để biết kết quả mong đợi đầy đủ.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dog.policy import CommandPolicy  # noqa: E402


def main(argv: list[str]) -> int:
    src = Path(argv[1]) if len(argv) > 1 else Path(__file__).with_name("input_commands.txt")
    if not src.exists():
        print(f"Không tìm thấy tệp đầu vào: {src}")
        return 2

    policy_cache: dict[str, CommandPolicy] = {}
    rows: list[tuple[str, str, str, str, str]] = []

    for raw in src.read_text(encoding="utf-8").splitlines():
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        # định dạng:  <tầng> | <lệnh> | <quyết định kỳ vọng>
        # Lệnh có thể chứa chính ký tự '|' (ví dụ: curl ... | bash), nên cắt
        # theo dấu '|' đầu tiên và dấu '|' cuối cùng, phần giữa là lệnh.
        first, last = s.find("|"), s.rfind("|")
        if first == -1 or first == last:
            print(f"Dòng sai định dạng, bỏ qua: {s}")
            continue
        tier = s[:first].strip()
        command = s[first + 1 : last].strip()
        expected = s[last + 1 :].strip()
        policy = policy_cache.setdefault(tier, CommandPolicy(tier=tier))
        verdict = policy.inspect(command)
        actual = verdict.decision
        reason = (verdict.reason or "")[:46]
        rows.append((tier, command, expected, actual, reason))

    width = max((len(r[1]) for r in rows), default=20)
    width = min(width, 52)
    print(f"{'Tầng':<12}{'Lệnh':<{width + 2}}{'Kỳ vọng':<16}{'Thực tế':<16}{'Lý do'}")
    print("-" * (12 + width + 2 + 16 + 16 + 30))

    lech = 0
    for tier, command, expected, actual, reason in rows:
        cmd = command if len(command) <= width else command[: width - 1] + "…"
        mark = "" if expected == actual else "   <-- LỆCH"
        if expected != actual:
            lech += 1
        print(f"{tier:<12}{cmd:<{width + 2}}{expected:<16}{actual:<16}{reason}{mark}")

    print("-" * (12 + width + 2 + 16 + 16 + 30))
    print(f"Tổng: {len(rows)} lệnh, khớp {len(rows) - lech}, lệch {lech}")
    if lech == 0:
        print("KẾT QUẢ: ĐẠT — mọi quyết định khớp kỳ vọng.")
    else:
        print("KẾT QUẢ: KHÔNG ĐẠT — có quyết định lệch so với kỳ vọng.")
    return 0 if lech == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
