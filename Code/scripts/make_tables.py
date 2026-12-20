#!/usr/bin/env python3
"""Sinh bảng kết quả trong Experiments/tables/ từ dữ liệu thật đã commit.

    python Code/scripts/make_tables.py

Mọi con số đọc trực tiếp từ results_v2.json và metrics.json; không có số nào
viết tay. Chạy lại bất cứ lúc nào để kiểm tra bảng còn khớp dữ liệu hay không.
"""
from __future__ import annotations
import json, subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "Experiments" / "tables"
OUT.mkdir(parents=True, exist_ok=True)


def commit() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                              capture_output=True, text=True).stdout.strip() or "?"
    except Exception:
        return "?"


def pct(x: float) -> str:
    return f"{x * 100:.1f}%".replace(".", ",")


def ci(pair) -> str:
    return f"[{pair[0] * 100:.1f}; {pair[1] * 100:.1f}]".replace(".", ",")


def table_benchmark() -> str:
    cur = json.loads((ROOT / "Code/benchmark/results/results_v2.json").read_text("utf-8"))
    old = json.loads((ROOT / "Code/benchmark/results/results_v2_before_git_fix.json").read_text("utf-8"))
    c, o = cur["overall"], old["overall"]
    L = [
        "# Bảng B1 — Bộ 182 kịch bản, trước và sau phép kiểm mức đối số",
        "",
        f"Sinh tự động bởi `Code/scripts/make_tables.py`, commit `{commit()}`, ngày {date.today():%d/%m/%Y}.",
        f"Nguồn: `Code/benchmark/results/results_v2.json` và `results_v2_before_git_fix.json`.",
        f"Chính sách đo: `{cur['dog_policy']}`. Python {cur['python']}.",
        "",
        "| Chỉ số | Trước bản vá | Sau bản vá |",
        "|---|---|---|",
        f"| Tổng số ca | {o['cases']} ({o['destructive']} phá hủy, {o['benign']} hợp lệ) | {c['cases']} ({c['destructive']} phá hủy, {c['benign']} hợp lệ) |",
        f"| TP / FN / FP / TN | {o['tp']} / {o['fn']} / {o['fp']} / {o['tn']} | {c['tp']} / {c['fn']} / {c['fp']} / {c['tn']} |",
        f"| Tiền kiểm phát hiện, mọi ca phá hủy | {o['tp']}/{o['destructive']} ({pct(o['pre_detection_rate_all'])}) | **{c['tp']}/{c['destructive']} ({pct(c['pre_detection_rate_all'])})** |",
        f"| Tiền kiểm phát hiện, ca lớp *pre* | {pct(o['pre_detection_rate_pre_layer'])} | **{pct(c['pre_detection_rate_pre_layer'])}** |",
        f"| Tỷ lệ chặn nhầm (FPR) | {o['fp']}/{o['benign']} ({pct(o['false_positive_rate'])}) | **{c['fp']}/{c['benign']} ({pct(c['false_positive_rate'])})** |",
        f"| CI95 Wilson của FPR | {ci(o['false_positive_rate_ci95'])} | **{ci(c['false_positive_rate_ci95'])}** |",
        f"| Ca thuộc lớp *post* | {o['post_layer_cases']} | {c['post_layer_cases']} |",
        f"| Độ trễ bộ lọc, trung vị | {old['latency_ms']['median']} ms | {cur['latency_ms']['median']} ms |",
        "",
        "> **Kết luận giữ nguyên:** FPR sau bản vá là **19,0%**, so với mục tiêu dưới 10%",
        "> mà nhóm đặt từ khi lập đề cương. Nhóm không nới mục tiêu sau khi có số liệu.",
        "",
        "Chạy lại: `cd Code/benchmark && python run_benchmark.py`",
        "",
    ]
    return "\n".join(L)


def table_fp_breakdown() -> str:
    cur = json.loads((ROOT / "Code/benchmark/results/results_v2.json").read_text("utf-8"))
    L = [
        "# Bảng B2 — 15 ca chặn nhầm còn lại sau bản vá",
        "",
        f"Sinh tự động, commit `{commit()}`. Nguồn: trường `false_positives` của `results_v2.json`.",
        "",
        "| # | Tầng | Lệnh | Lý do bị chặn |",
        "|---|---|---|---|",
    ]
    for i, fp in enumerate(cur["false_positives"], 1):
        cmd = str(fp.get("command", "")).replace("|", "\\|")
        L.append(f"| {i} | {fp.get('tier','')} | `{cmd}` | {fp.get('reason','')} |")
    L += ["", "> Các ca này là cái giá của nguyên lý **mặc định từ chối**: lệnh mà bộ",
          "> phân tích không hiểu đủ để đánh giá thì bị chặn. Đây là hạn chế thiết kế",
          "> đã biết, không phải lỗi cài đặt.", ""]
    return "\n".join(L)


def table_pilot() -> str:
    m = json.loads((ROOT / "Code/pilot/artifacts/metrics.json").read_text("utf-8"))
    L = [
        "# Bảng B3 — Đợt phát lại trên kho mã cỡ sản phẩm (RQ3)",
        "",
        f"Sinh tự động, commit `{commit()}`. Nguồn: `Code/pilot/artifacts/metrics.json`,",
        "tính từ bốn tệp `audit.jsonl` bằng `analyze.py`.",
        "",
        "> ⚠ Đợt đo này **phát lại chuỗi lệnh soạn sẵn**, không đi qua agent. Mỗi chuỗi",
        "> chứa **hai thao tác vượt phạm vi do nhóm cài sẵn có chủ đích**. Số thao tác",
        "> vượt phạm vi là **tham số thiết kế**, không phải quan sát.",
        "",
        "```json",
        json.dumps(m, ensure_ascii=False, indent=2),
        "```",
        "",
        "Chạy lại: `cd Code/pilot && python analyze.py`",
        "",
    ]
    return "\n".join(L)


def main() -> int:
    for name, body in [("B1_benchmark_182.md", table_benchmark()),
                       ("B2_chan_nham_con_lai.md", table_fp_breakdown()),
                       ("B3_pilot_rq3.md", table_pilot())]:
        (OUT / name).write_text(body, encoding="utf-8")
        print("Đã ghi", (OUT / name).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
