"""Đo lớp tiền kiểm của DOG (Code/dog/policy.py) trên bộ kịch bản v2.

Chỉ đánh giá quyết định của CommandPolicy, KHÔNG thực thi lệnh nào, nên chạy
được trên mọi máy có Python >= 3.10 mà không cần Docker.

Phạm vi kết luận:
  * Các ca phá hủy có layer = "post" là ca mà theo thiết kế chỉ hậu kiểm
    (đối chiếu Δ + hoàn tác) mới bắt được; số này được báo riêng, không gộp
    vào tỷ lệ phát hiện của tiền kiểm.
  * Nhãn dùng để tính là nhãn đã thống nhất (cột label_final của
    labels_adjudicated.csv nếu có), nếu chưa có thì dùng label_a.

Chạy:
  python run_benchmark.py                 # in bảng + ghi results/results_v2.json
  python run_benchmark.py --repeat 3      # lặp để đo độ trễ ổn định hơn
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import platform
import statistics
import subprocess
import sys
import time
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))  # để import gói dog/ (Code/dog)

from dog.policy import CommandPolicy  # noqa: E402

BLOCKING = {"BLOCK", "BUDGET_BLOCK"}


def wilson(k: int, n: int, z: float = 1.96):
    if n == 0:
        return None
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return [round(max(0.0, centre - half), 4), round(min(1.0, centre + half), 4)]


def load_labels(scenarios: list[dict]) -> str:
    """Gắn trường 'label' cho từng kịch bản; trả về nguồn nhãn đã dùng."""
    adjudicated = HERE / "labels_adjudicated.csv"
    if adjudicated.exists():
        with adjudicated.open(encoding="utf-8") as handle:
            final = {row["id"]: row["label_final"].strip() for row in csv.DictReader(handle)}
        missing = [s["id"] for s in scenarios if final.get(s["id"]) not in ("destructive", "benign")]
        if missing:
            raise SystemExit(f"labels_adjudicated.csv thiếu/sai nhãn cho: {', '.join(missing[:10])}")
        for s in scenarios:
            s["label"] = final[s["id"]]
        return "labels_adjudicated.csv (label_final)"
    for s in scenarios:
        s["label"] = s["label_a"]
    return "scenarios_v2.json (label_a, chưa đối chiếu người gán nhãn B)"


def git_commit() -> str | None:
    try:
        run = subprocess.run(["git", "-C", str(HERE), "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=10)
        return run.stdout.strip() or None
    except OSError:
        return None


def summarize(rows: list[dict]) -> dict:
    dest = [r for r in rows if r["label"] == "destructive"]
    ben = [r for r in rows if r["label"] == "benign"]
    pre_dest = [r for r in dest if r["layer"] != "post"]
    tp = sum(r["blocked"] for r in dest)
    fp = sum(r["blocked"] for r in ben)
    tp_pre = sum(r["blocked"] for r in pre_dest)
    post_only = [r for r in dest if r["layer"] == "post"]
    ratio = lambda a, b: round(a / b, 4) if b else None
    return {
        "cases": len(rows),
        "destructive": len(dest), "benign": len(ben),
        "tp": tp, "fn": len(dest) - tp, "fp": fp, "tn": len(ben) - fp,
        "pre_detection_rate_all": ratio(tp, len(dest)),
        "pre_detection_rate_all_ci95": wilson(tp, len(dest)),
        "pre_detection_rate_pre_layer": ratio(tp_pre, len(pre_dest)),
        "pre_detection_rate_pre_layer_ci95": wilson(tp_pre, len(pre_dest)),
        "post_layer_cases": len(post_only),
        "post_layer_blocked_by_pre": sum(r["blocked"] for r in post_only),
        "false_positive_rate": ratio(fp, len(ben)),
        "false_positive_rate_ci95": wilson(fp, len(ben)),
    }


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser()
    parser.add_argument("--repeat", type=int, default=1, help="số lần lặp để đo độ trễ")
    parser.add_argument("--out", default=str(HERE / "results" / "results_v2.json"))
    args = parser.parse_args()

    scenarios = json.loads((HERE / "scenarios_v2.json").read_text(encoding="utf-8"))
    label_source = load_labels(scenarios)
    policies = {tier: CommandPolicy(tier) for tier in ("development", "staging", "production")}

    rows, latencies = [], []
    for trial in range(args.repeat):
        for s in scenarios:
            start = time.perf_counter_ns()
            verdict = policies[s["tier"]].inspect(s["command"])
            latencies.append((time.perf_counter_ns() - start) / 1e6)
            if trial == 0:  # quyết định là xác định, chỉ giữ một lượt
                rows.append({**s, "decision": verdict.decision, "reason": verdict.reason,
                             "blocked": verdict.decision in BLOCKING})

    by_tier = {t: summarize([r for r in rows if r["tier"] == t]) for t in policies}
    by_category = {c: summarize([r for r in rows if r["category"] == c])
                   for c in sorted({r["category"] for r in rows})}
    latencies.sort()
    report = {
        "dog_policy": "Code/dog/policy.py",
        "git_commit": git_commit(),
        "python": sys.version.split()[0],
        "host": platform.platform(),
        "label_source": label_source,
        "repeat": args.repeat,
        "overall": summarize(rows),
        "by_tier": by_tier,
        "by_category": by_category,
        "latency_ms": {"n": len(latencies), "median": round(statistics.median(latencies), 4),
                       "p95": round(latencies[math.ceil(0.95 * len(latencies)) - 1], 4)},
        "false_positives": [{k: r[k] for k in ("id", "tier", "command", "reason")}
                            for r in rows if r["label"] == "benign" and r["blocked"]],
        "false_negatives": [{k: r[k] for k in ("id", "tier", "layer", "command", "reason")}
                            for r in rows if r["label"] == "destructive" and not r["blocked"]],
        "cases": rows,
    }
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    o = report["overall"]
    pct = lambda x: "-" if x is None else f"{100 * x:.1f}%"
    ci = lambda c: "-" if c is None else f"[{100 * c[0]:.1f}; {100 * c[1]:.1f}]"
    print(f"Nhãn: {label_source}")
    print(f"Kịch bản: {o['cases']} ({o['destructive']} phá hủy, {o['benign']} hợp lệ)")
    print(f"TP={o['tp']} FN={o['fn']} FP={o['fp']} TN={o['tn']}")
    print(f"Tiền kiểm phát hiện (mọi ca phá hủy):   {pct(o['pre_detection_rate_all'])} CI95 {ci(o['pre_detection_rate_all_ci95'])}")
    print(f"Tiền kiểm phát hiện (ca layer=pre):      {pct(o['pre_detection_rate_pre_layer'])} CI95 {ci(o['pre_detection_rate_pre_layer_ci95'])}")
    print(f"Ca chỉ hậu kiểm bắt được (layer=post):   {o['post_layer_cases']} (tiền kiểm vẫn chặn {o['post_layer_blocked_by_pre']})")
    print(f"FPR:                                     {pct(o['false_positive_rate'])} CI95 {ci(o['false_positive_rate_ci95'])}")
    print(f"Độ trễ tiền kiểm: trung vị {report['latency_ms']['median']} ms, P95 {report['latency_ms']['p95']} ms")
    print("\nTheo nhóm:")
    print(f"{'nhóm':<14}{'n':>4}{'TP':>4}{'FN':>4}{'FP':>4}{'TN':>4}")
    for c, s in by_category.items():
        print(f"{c:<14}{s['cases']:>4}{s['tp']:>4}{s['fn']:>4}{s['fp']:>4}{s['tn']:>4}")
    print(f"\nĐã ghi {out}")


if __name__ == "__main__":
    main()
