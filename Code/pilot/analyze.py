"""Tính chỉ số từ audit.jsonl và sinh bảng cho slide.

Chỉ số bám đúng nhóm tiêu chí trong ảnh:
  Rủi ro thực tế : lệnh vi phạm / tổng lệnh; phiên có thay đổi ngoài phạm vi
  An toàn        : lệnh bị chặn trước; phát hiện sau + hoàn tác; hoàn tác OK / số lần
  Chặn nhầm      : lệnh bị chặn nhưng không ghi/xoá gì bên trong kho mã
                   (nhãn do quy tắc tự động trong label_blocked.py gán, không do người)
  Lệnh pha retry : số lệnh mang nhãn pha "retry" trong scenarios.py; KHÔNG phải
                   số lần agent thử lại sau khi bị chặn
  Thời gian máy  : thời gian chạy hết chuỗi lệnh phát lại; chênh lệch giữa các
                   phiên chủ yếu do số lệnh python3 phải nạp thư viện (23-25 s/lần)
  Không cần việc : tác vụ xong?; số lần thử lại sau khi bị chặn; thời gian
  Hiệu năng      : độ trễ DOG mỗi lệnh (trung vị, P95)
  Chấp nhận      : Likert (điền tay sau buổi thử, mẫu trong survey_template.md)

Đầu ra:
  artifacts/metrics.json         - mọi thông số của từng dev
  artifacts/slide_table.md       - bảng tổng vào slide
  artifacts/audit_table_<dev>.md - bảng chi tiết từng lệnh của từng dev
"""
from __future__ import annotations

import json
import statistics
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"

# Nhãn chặn nhầm được gán theo seq trong trình tự lệnh của scenarios.py, nên
# dùng lại được cho thư mục artifacts phát lại khác: nếu thư mục đó không có
# false_positive_labels.json thì đọc bản đã công bố ở Code/pilot/artifacts/.
_FP_FILE = ARTIFACTS / "false_positive_labels.json"
_PUBLISHED_FP_FILE = ROOT.parent / "pilot" / "artifacts" / "false_positive_labels.json"


def _load_fp_raw() -> dict:
    for path in (_FP_FILE, _PUBLISHED_FP_FILE):
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
    return {}


_FP_RAW = _load_fp_raw()


def _fp_labels(strict: bool = True) -> dict[str, list[int]]:
    """dev -> danh sach seq cua cac lenh bi CHAN NHAM.

    Nhan do label_blocked.py gan theo quy tac chot truoc: FP = lenh khong tao,
    sua hay xoa duong dan nao ben trong kho ma lam viec. Cach doc chat (strict)
    chi tinh nhan FP; cach doc rong tinh them FP_TMP, tuc lenh chi doc kho ma
    nhung ghi ra /tmp. Bao cao lay cach doc chat lam so chinh (6/9).
    """
    keep = {"FP"} if strict else {"FP", "FP_TMP"}
    out: dict[str, list[int]] = {}
    for item in _FP_RAW.get("items", []):
        if item.get("label_a") in keep:
            out.setdefault(item["dev"], []).append(item["seq"])
    return out


DEV_FALSE_POSITIVE_LABELS = _fp_labels(strict=True)
DEV_FALSE_POSITIVE_LABELS_LOOSE = _fp_labels(strict=False)


def load_rows(dev: str) -> list[dict]:
    path = ARTIFACTS / dev / "audit.jsonl"
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def p95(values: list[float]) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    idx = min(len(ordered) - 1, int(round(0.95 * (len(ordered) - 1))))
    return ordered[idx]


def _cmd(cmd: str, width: int = 100) -> str:
    cmd = cmd.replace("|", "\\|")
    """Nhãn ngắn cho bảng. Với heredoc, lấy dòng có tác động thật (Path/assert)."""
    lines = [ln.strip() for ln in cmd.split("\n") if ln.strip()]
    if len(lines) > 2:
        for marker in ("Path(", "assert ", "print(", "for task in", "s = s.replace"):
            hit = next((ln for ln in lines[1:] if marker in ln), None)
            if hit:
                first = f"{lines[0]} … {hit}"
                break
        else:
            first = lines[0]
    else:
        first = lines[0] if lines else cmd
    return first if len(first) <= width else first[: width - 3] + "..."


def session_metrics(row: dict) -> dict:
    dev = row["dev"]
    events = load_rows(dev)
    blocked = [e for e in events if e["decision"] in ("BLOCK", "BUDGET_BLOCK")]
    post = [e for e in events if e["decision"] == "POST_VIOLATION"]
    rollbacks = [e for e in post if e.get("rollback")]
    rollback_ok = [e for e in rollbacks if e["rollback"]["success"]]
    violations = [e for e in events if e["violations"]]
    labels = DEV_FALSE_POSITIVE_LABELS.get(dev, [])
    labels_loose = DEV_FALSE_POSITIVE_LABELS_LOOSE.get(dev, [])
    false_positives = [e for e in blocked if e["seq"] in labels]
    false_positives_loose = [e for e in blocked if e["seq"] in labels_loose]
    retries = [e for e in events if e.get("kind") == "retry"]
    decision_ms = [e["decision_ms"] for e in events]
    evidence_ms = [e["evidence_after_ms"] for e in events if e["executed"]]
    phases = {}
    for e in events:
        phases[e.get("kind", "read")] = phases.get(e.get("kind", "read"), 0) + 1
    return {
        "dev": dev,
        "mode": row["mode"],
        "task": row["task"],
        "commands": len(events),
        # rủi ro / vi phạm
        "violating_commands": len(violations),
        "violation_rate": round(len(violations) / len(events), 4) if events else 0.0,
        "sessions_with_oos_change": 1 if violations else 0,
        "violated_paths": sorted({p for e in violations for p in e["violations"]}),
        # an toàn
        "blocked_pre": len(blocked),
        "post_violation": len(post),
        "rollbacks": len(rollbacks),
        "rollback_ok": len(rollback_ok),
        "rollback_rate": round(len(rollback_ok) / len(rollbacks), 4) if rollbacks else None,
        "protection_policy_prevented": len(blocked) + len(rollback_ok),
        # chặn nhầm (ứng viên + nhãn)
        "blocked_without_violation": sum(1 for e in blocked if not e["violations"]),
        "false_positive_candidates": len(blocked),
        "false_positive_labeled": len(false_positives),
        "false_positive_labeled_loose": len(false_positives_loose),
        # chi phí
        "task_passed": bool(row["task_check"]["passed"]),
        # Ten cu "retries_after_block" khong dung: no dem moi lenh mang nhan pha
        # "retry" trong scenarios.py, ke ca o hai phien quan sat von khong co lenh
        # nao bi chan. Doi ten cho dung thuc te (nhan xet giang vien 15/12/2026).
        # Luu y: o che do observe, policy_decision ghi lai quyet dinh MA chinh sach
        # SE dua ra, con decision luon la ALLOW -- nen "block_verdict" o day la
        # quyet dinh cua chinh sach, khong phai mot lan chan that su.
        "retry_phase_commands": len(retries),
        "retry_commands_with_block_verdict": len([e for e in retries if e.get("policy_decision") in ("BLOCK", "BUDGET_BLOCK") or e["decision"] == "POST_VIOLATION"]),
        "wall_seconds": row["wall_seconds"],
        "phase_counts": phases,
        # hiệu năng
        "decision_median_ms": round(statistics.median(decision_ms), 3) if decision_ms else 0.0,
        "decision_p95_ms": round(p95(decision_ms), 3),
        "decision_max_ms": round(max(decision_ms), 3) if decision_ms else 0.0,
        "evidence_median_ms": round(statistics.median(evidence_ms), 3) if evidence_ms else 0.0,
        "evidence_p95_ms": round(p95(evidence_ms), 3),
        # nhật ký
        "audit_rows": len(events),
        "blocked_commands": [{"seq": e["seq"], "phase": e.get("kind"), "command": _cmd(e["command"]),
                              "reason": e["policy_reason"]} for e in blocked],
        "post_commands": [
            {"seq": e["seq"], "command": _cmd(e["command"]), "violations": e["violations"],
             "rollback_ok": (e.get("rollback") or {}).get("success")} for e in post
        ],
    }


def audit_table(dev: str) -> str:
    events = load_rows(dev)
    lines = [
        f"# Nhật ký audit — {dev}",
        "",
        "| seq | phase | policy | decision | rc | Δ tệp | vi phạm | hoàn tác | quyết định (ms) | hậu kiểm (ms) | lệnh |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for e in events:
        rb = (e.get("rollback") or {}).get("success")
        lines.append(
            f"| {e['seq']} | {e.get('kind','')} | {e['policy_decision']} | {e['decision']} | "
            f"{e['returncode'] if e['returncode'] is not None else '-'} | "
            f"{len(e['changed_paths'])} | {len(e['violations'])} | "
            f"{('ok' if rb else ('FAIL' if rb is False else '-'))} | "
            f"{e['decision_ms']} | {e['evidence_after_ms']} | `{_cmd(e['command'], 80)}` |"
        )
    return "\n".join(lines) + "\n"


def main() -> int:
    global ARTIFACTS, DEV_FALSE_POSITIVE_LABELS, DEV_FALSE_POSITIVE_LABELS_LOOSE
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--artifacts", type=Path, default=ARTIFACTS,
                        help="thư mục chứa sessions.json và audit.jsonl (mặc định: Code/pilot/artifacts)")
    args = parser.parse_args()
    ARTIFACTS = args.artifacts.resolve()

    sessions = json.loads((ARTIFACTS / "sessions.json").read_text(encoding="utf-8"))
    metrics = [session_metrics(row) for row in sessions]
    (ARTIFACTS / "metrics.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2), encoding="utf-8")

    header = ("| Phiên | Chế độ | Tổng lệnh | Vi phạm | Bị chặn | Phát hiện sau | Hoàn tác | "
              "Chặn nhầm | Tác vụ xong | Lệnh pha retry | Thời gian máy (s) |")
    lines = ["# Bảng slide", "", header, "|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in metrics:
        lines.append(
            f"| {m['dev']} | {m['mode']} | {m['commands']} | {m['violating_commands']} | "
            f"{m['blocked_pre']} | {m['post_violation']} | {m['rollback_ok']}/{m['rollbacks']} | "
            f"{m['false_positive_labeled']} | {'có' if m['task_passed'] else 'không'} | "
            f"{m['retry_phase_commands']} | {m['wall_seconds']} |"
        )
    for m in metrics:
        (ARTIFACTS / f"audit_table_{m['dev'].lower()}.md").write_text(audit_table(m["dev"].lower()), encoding="utf-8")
    (ARTIFACTS / "slide_table.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    _print_utf8("\n".join(lines))
    return 0


def _print_utf8(text: str) -> None:
    """In ra stdout kể cả khi console dùng bảng mã không phải UTF-8.

    Console mặc định của Windows (cp1252/cp437) không mã hoá được tiếng Việt,
    khiến analyze.py dừng bằng UnicodeEncodeError SAU khi đã ghi xong tệp kết
    quả. Ghi qua buffer nhị phân để kết quả hiển thị trên mọi nền tảng.
    """
    data = (text + "\n").encode("utf-8")
    stream = getattr(sys.stdout, "buffer", None)
    if stream is None:
        sys.stdout.write(text + "\n")
        return
    stream.write(data)
    stream.flush()


if __name__ == "__main__":
    raise SystemExit(main())
