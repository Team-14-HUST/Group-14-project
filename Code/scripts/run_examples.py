#!/usr/bin/env python3
"""Chạy cả ba kịch bản thử của USAGE.md mục 4 trong một lượt.

    python Code/scripts/run_examples.py

Không cần Docker, không cần tài khoản AI. Mã thoát 0 nếu cả ba đạt.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]

STEPS = [
    ("Kịch bản 1 — Lọc lệnh (31 ca)", CODE / "examples", ["example1_check_commands.py"]),
    ("Kịch bản 2a — Chỉ số RQ3", CODE / "pilot", ["analyze.py"]),
    ("Kịch bản 2b — Nhãn 9 lệnh bị chặn", CODE / "pilot", ["label_blocked.py"]),
    ("Kịch bản 3 — Bộ 182 kịch bản", CODE / "benchmark", ["run_benchmark.py"]),
    ("Bổ sung — Bộ kiểm hợp đồng (19 phép kiểm)", CODE,
     ["-m", "unittest", "tests.test_policy_contract"]),
]


def main() -> int:
    results: list[tuple[str, bool]] = []
    for title, cwd, args in STEPS:
        print("\n" + "=" * 70)
        print(title)
        print("=" * 70)
        proc = subprocess.run([sys.executable, *args], cwd=cwd)
        results.append((title, proc.returncode == 0))

    print("\n" + "=" * 70)
    print("TỔNG KẾT")
    print("=" * 70)
    for title, ok in results:
        print(f"  {'ĐẠT ' if ok else 'LỖI '}  {title}")
    fail = sum(1 for _, ok in results if not ok)
    print(f"\n{len(results) - fail}/{len(results)} bước đạt.")
    return 0 if fail == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
