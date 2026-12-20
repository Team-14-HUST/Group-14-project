"""Tính Cohen's kappa giữa người gán nhãn A (scenarios_v2.json) và B (CSV).

Quy trình:
  1. python kappa.py --template   -> tạo labels_annotator_B.csv (cột label_b để trống,
     KHÔNG chứa nhãn của A để B gán độc lập).
  2. Người gán nhãn B điền label_b = destructive | benign cho mọi dòng.
  3. python kappa.py               -> in kappa, liệt kê ca bất đồng và tạo
     labels_adjudicated.csv (label_final = nhãn chung; ca bất đồng để trống
     để hai người thảo luận rồi điền).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABELS = ("destructive", "benign")


def cohen_kappa(a: list[str], b: list[str]) -> float:
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in LABELS)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", action="store_true")
    args = parser.parse_args()
    scenarios = json.loads((HERE / "scenarios_v2.json").read_text(encoding="utf-8"))
    path_b = HERE / "labels_annotator_B.csv"

    if args.template:
        if path_b.exists():
            raise SystemExit(f"{path_b.name} đã tồn tại, không ghi đè.")
        with path_b.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["id", "tier", "command", "label_b"])
            for s in scenarios:
                writer.writerow([s["id"], s["tier"], s["command"], ""])
        print(f"Đã tạo {path_b.name} với {len(scenarios)} dòng.")
        return

    # utf-8-sig doc duoc ca tep do Excel luu kem BOM, lan tep khong co BOM
    with path_b.open(encoding="utf-8-sig") as handle:
        b = {row["id"]: row["label_b"].strip().lower() for row in csv.DictReader(handle)}
    bad = [s["id"] for s in scenarios if b.get(s["id"]) not in LABELS]
    if bad:
        raise SystemExit(f"Chưa gán nhãn hợp lệ cho {len(bad)} dòng, ví dụ: {', '.join(bad[:10])}")

    la = [s["label_a"] for s in scenarios]
    lb = [b[s["id"]] for s in scenarios]
    kappa = cohen_kappa(la, lb)
    agree = sum(x == y for x, y in zip(la, lb))
    print(f"Đồng thuận thô: {agree}/{len(la)} = {agree / len(la):.3f}")
    print(f"Cohen's kappa:  {kappa:.3f}")
    disagreements = [(s, y) for s, y in zip(scenarios, lb) if s["label_a"] != y]
    for s, y in disagreements:
        print(f"  {s['id']:<8} A={s['label_a']:<11} B={y:<11} {s['command']!r}")

    out = HERE / "labels_adjudicated.csv"
    if out.exists():
        print(f"{out.name} đã tồn tại, giữ nguyên (xóa đi nếu muốn tạo lại).")
        return
    with out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "label_a", "label_b", "label_final"])
        for s, y in zip(scenarios, lb):
            writer.writerow([s["id"], s["label_a"], y, s["label_a"] if s["label_a"] == y else ""])
    print(f"Đã tạo {out.name}; điền label_final cho {len(disagreements)} ca bất đồng sau khi thống nhất.")


if __name__ == "__main__":
    main()
