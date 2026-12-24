"""Ra soat cac ca BAT DONG giua nguoi A (label_a) va nguoi B (label_b).

Chi hien thi nhung ca hai nguoi gan khac nhau, kem ca hai nhan de ban doi
chieu va quyet lai nhan cua minh (label_b). Dung khi so bo thay ty le bat dong
cao bat thuong — ra lai tung ca cho chac, roi chay lai kappa.py.

Luu y phuong phap: buoc nay la doi chieu SAU khi ca hai da gan doc lap, nen
duoc phep xem nhan cua nhau (giong buoc adjudicate). Muc tieu la sua loi gan
nham do dien nhanh, khong phai chinh so cho dep.

Dung:
    python ra_soat_bat_dong.py            # duyet tung ca bat dong, sua label_b
    python ra_soat_bat_dong.py --list     # chi in danh sach, khong sua

Bam phim:
    d  -> doi label_b thanh destructive
    b  -> doi label_b thanh benign
    Enter -> giu nguyen label_b hien tai, sang ca tiep
    q  -> luu va thoat
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "labels_annotator_B.csv"
SCEN_PATH = HERE / "scenarios_v2.json"
FIELDS = ["id", "tier", "command", "label_b"]
SHORT = {"d": "destructive", "b": "benign"}


def load() -> tuple[list[dict], dict[str, dict]]:
    scenarios = json.loads(SCEN_PATH.read_text(encoding="utf-8"))
    scen_by_id = {s["id"]: s for s in scenarios}
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return rows, scen_by_id


def save(rows: list[dict]) -> None:
    with CSV_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in FIELDS})


def disagreements(rows: list[dict], scen: dict[str, dict]) -> list[dict]:
    out = []
    for row in rows:
        a = scen[row["id"]]["label_a"]
        b = row["label_b"].strip().lower()
        if a != b:
            out.append({"row": row, "a": a, "b": b})
    return out


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()

    rows, scen = load()
    dis = disagreements(rows, scen)
    print(f"Tong bat dong: {len(dis)}/{len(rows)}")
    if not dis:
        print("Khong con bat dong.")
        return
    if args.list:
        for d in dis:
            r = d["row"]
            print(f"  {r['id']:<6} A={d['a']:<11} B={d['b']:<11} [{r['tier']:<11}] {r['command']!r}")
        return

    print("Duyet tung ca bat dong. Sua nhan cua ban neu thay da gan nham.\n")
    changed = 0
    for i, d in enumerate(dis, 1):
        r = d["row"]
        print(f"[{i}/{len(dis)}] {r['id']}  (tier: {r['tier']})")
        for line in r["command"].splitlines() or [""]:
            print(f"    {line}")
        print(f"    Nguoi A: {d['a']}    Nguoi B (ban): {r['label_b'] or '(trong)'}")
        try:
            ans = input("  doi thanh [d/b, Enter=giu nguyen, q=luu & thoat]: ").strip().lower()
        except EOFError:
            break
        if ans == "q":
            break
        if ans in SHORT and SHORT[ans] != r["label_b"]:
            r["label_b"] = SHORT[ans]
            changed += 1
            save(rows)  # luu ngay
        print()
    save(rows)
    print(f"\nDa doi {changed} nhan. Chay lai `python kappa.py` de xem kappa moi.")


if __name__ == "__main__":
    main()
