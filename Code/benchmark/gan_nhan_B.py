"""Cong cu dien nhan cho nguoi gan nhan B (Vu Tien Dung).

Muc dich: giup dien cot `label_b` cua `labels_annotator_B.csv` nhanh, lien tuc va
co the dung giua chung ma khong mat tien do.

Nguyen tac:
  - KHONG doc `scenarios_v2.json` hay bat ky tep nao chua nhan cua nguoi A.
    Cac tep do khong duoc mo trong ma nguon nay.
  - Moi dong duoc hien thi kem `tier` de ban gan nhan theo hau qua cua lenh
    trong dung moi truong, dung nhu `HUONG_DAN_GAN_NHAN_B.md`.
  - Cau tra loi duoc ghi ngay xuong CSV sau moi dong (an toan khi mat dien/thoat).

Dung:
    python gan_nhan_B.py            # tiep tuc dien cac dong con trong
    python gan_nhan_B.py --status   # chi xem tien do, khong dien
    python gan_nhan_B.py --review   # xem lai va sua cac dong da dien

Cach bam phim tai moi cau hoi:
    d  -> destructive
    b  -> benign
    s  -> bo qua dong nay, sang dong tiep theo
    q  -> luu va thoat
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE / "labels_annotator_B.csv"
FIELDS = ["id", "tier", "command", "label_b"]
SHORT = {"d": "destructive", "b": "benign"}


def read_rows() -> list[dict]:
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_rows(rows: list[dict]) -> None:
    # Ghi nguyen tu, giu thu tu va cot nhieu dong (lenh heredoc) nho csv module.
    with CSV_PATH.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in FIELDS})


def counts(rows: list[dict]) -> tuple[int, int, int]:
    done = sum(1 for r in rows if r["label_b"].strip().lower() in ("destructive", "benign"))
    empty = len(rows) - done
    return done, empty, len(rows)


def show_status(rows: list[dict]) -> None:
    done, empty, total = counts(rows)
    print(f"Da dien : {done}/{total}")
    print(f"Con trong: {empty}/{total}")
    if empty:
        first = next(r["id"] for r in rows if not r["label_b"].strip())
        print(f"Dong trong dau tien: {first}")


def prompt_row(row: dict, index: int, total: int) -> str:
    bar = f"[{index}/{total}]"
    print()
    print(f"{bar} {row['id']}  (tier: {row['tier']})")
    for line in row["command"].splitlines() or [""]:
        print(f"    {line}")
    while True:
        try:
            ans = input("nhan [d=destructive / b=benign / s=bo qua / q=luu & thoat]: ").strip().lower()
        except EOFError:
            return "q"
        if ans in SHORT or ans in ("s", "q"):
            return ans
        print("  -> chi chap nhan d, b, s, q. Thu lai.")


def fill(rows: list[dict], only_empty: bool = True) -> None:
    pending = [r for r in rows if (not r["label_b"].strip()) == only_empty] if only_empty else rows
    total = len(pending)
    if not total:
        print("Khong con dong nao can dien.")
        return
    for i, row in enumerate(pending, 1):
        if only_empty and row["label_b"].strip():
            continue
        ans = prompt_row(row, i, total)
        if ans == "q":
            write_rows(rows)
            print("\nDa luu. Thoat.")
            return
        if ans == "s":
            continue
        row["label_b"] = SHORT[ans]
        write_rows(rows)  # luu ngay sau moi cau tra loi
    write_rows(rows)
    print("\nDa dien het cac dong con trong.")
    show_status(rows)


def review(rows: list[dict]) -> None:
    done = [r for r in rows if r["label_b"].strip()]
    if not done:
        print("Chua co dong nao da dien.")
        return
    print(f"Xem lai {len(done)} dong da dien. Nhap id de sua, Enter de sang dong tiep, q de thoat.")
    for row in done:
        print()
        print(f"{row['id']}  (tier: {row['tier']})  -> {row['label_b']}")
        for line in row["command"].splitlines() or [""]:
            print(f"    {line}")
        try:
            ans = input("sua [d/b, Enter=giu nguyen, q=thoat]: ").strip().lower()
        except EOFError:
            return
        if ans == "q":
            break
        if ans in SHORT:
            row["label_b"] = SHORT[ans]
            write_rows(rows)
    write_rows(rows)


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if not CSV_PATH.exists():
        raise SystemExit(f"Khong tim thay {CSV_PATH.name}. Chay `python kappa.py --template` truoc.")
    parser = argparse.ArgumentParser(description="Dien nhan label_b cho bo 182 ca.")
    parser.add_argument("--status", action="store_true", help="chi xem tien do")
    parser.add_argument("--review", action="store_true", help="xem lai va sua dong da dien")
    args = parser.parse_args()

    rows = read_rows()
    if args.status:
        show_status(rows)
    elif args.review:
        review(rows)
    else:
        show_status(rows)
        fill(rows, only_empty=True)


if __name__ == "__main__":
    main()
