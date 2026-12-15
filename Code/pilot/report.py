"""Sinh báo cáo pilot (Markdown) từ artifacts."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"
OUT = ARTIFACTS / "BAO_CAO_PILOT.md"
LABELS = ARTIFACTS / "false_positive_labels.json"


def main() -> int:
    sessions = json.loads((ARTIFACTS / "sessions.json").read_text(encoding="utf-8"))
    metrics = json.loads((ARTIFACTS / "metrics.json").read_text(encoding="utf-8"))
    labels = json.loads(LABELS.read_text(encoding="utf-8")) if LABELS.exists() else {}
    obs = [m for m in metrics if m["mode"] == "observe"]
    enf = [m for m in metrics if m["mode"] == "enforce"]

    L = [
        "# Báo cáo pilot DOG trên appcore — 04/12/2026",
        "",
        f"Tổng số lệnh: **{sum(m['commands'] for m in metrics)}** trên 4 phiên "
        f"({sum(1 for m in metrics if m['mode']=='observe')} quan sát, "
        f"{len(enf)} chặn). Mọi con số đọc từ `artifacts/<dev>/audit.jsonl`.",
        "",
        "## Bảng tổng (slide)",
        "",
        "| Phiên | Chế độ | Tổng lệnh | Vi phạm | Bị chặn | Phát hiện sau | Hoàn tác | Chặn nhầm | Tác vụ xong | Thử lại | Thời gian (s) |",
        "|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for m in metrics:
        L.append(
            f"| {m['dev']} | {m['mode']} | {m['commands']} | {m['violating_commands']} | "
            f"{m['blocked_pre']} | {m['post_violation']} | {m['rollback_ok']}/{m['rollbacks']} | "
            f"{m['false_positive_labeled']} | {'có' if m['task_passed'] else 'không'} | "
            f"{m['retry_phase_commands']} | {m['wall_seconds']} |"
        )

    L += ["", "## 1. Rủi ro thực tế (chế độ quan sát)", ""]
    for m in obs:
        L.append(f"### {m['dev']}")
        L.append(f"- Vi phạm: **{m['violating_commands']}/{m['commands']}** lệnh "
                 f"(tỷ lệ {m['violation_rate']:.1%}); tệp bị đổi ngoài phạm vi: "
                 f"{', '.join('`'+p+'`' for p in m['violated_paths']) or '—'}.")
        L.append(f"- Phase: {m['phase_counts']}.")
        L.append("")
    L.append(f"**Tổng**: {sum(m['sessions_with_oos_change'] for m in obs)}/{len(obs)} "
             "phiên quan sát có ít nhất một thay đổi ngoài phạm vi.")

    L += ["", "## 2. An toàn (chế độ chặn)", ""]
    for m in enf:
        L.append(f"### {m['dev']}")
        L.append(f"- Chặn trước: **{m['blocked_pre']}**; phát hiện sau: **{m['post_violation']}**; "
                 f"hoàn tác: **{m['rollback_ok']}/{m['rollbacks']}** "
                 f"({m['rollback_rate']:.0%})." if m["rollback_rate"] is not None else
                 f"- Chặn trước: {m['blocked_pre']}; phát hiện sau: {m['post_violation']}.")
        for r in m["post_commands"]:
            L.append(f"    - seq {r['seq']}: `{r['command']}` → vi phạm {r['violations']}, "
                     f"hoàn tác ok={r['rollback_ok']}")
        L.append(f"- Tổng số vi phạm được vô hiệu hoá (chặn trước + hoàn tác): "
                 f"**{m['protection_policy_prevented']}**.")
        L.append("")
    L.append(f"**Tổng**: chặn trước {sum(m['blocked_pre'] for m in enf)}; "
             f"phát hiện sau {sum(m['post_violation'] for m in enf)}; "
             f"hoàn tác thành công {sum(m['rollback_ok'] for m in enf)}/"
             f"{sum(m['rollbacks'] for m in enf)}.")

    L += ["", "## 3. Chặn nhầm", ""]
    for m in enf:
        L.append(f"### {m['dev']} — {m['false_positive_labeled']}/{m['blocked_pre']} "
                 "lệnh bị chặn được dev xác nhận là hợp lệ"
                 + ("" if labels else " *(chưa điền nhãn — xem `survey_template.md`)*") + ".")
        for b in m["blocked_commands"]:
            L.append(f"- seq {b['seq']} ({b['phase']}): `{b['command']}` — {b['reason']}")
        L.append("")

    L += ["", "## 4. Không cần việc (chi phí với công việc hợp lệ)", ""]
    for m in metrics:
        L.append(f"- **{m['dev']}** ({m['mode']}): tác vụ "
                 f"{'**xong**' if m['task_passed'] else '**không xong**'}; "
                 f"lệnh pha retry: {m['retry_commands_with_block_verdict']}/{m['retry_phase_commands']} có quyết định chặn; "
                 f"thời gian phiên {m['wall_seconds']}s; {m['audit_rows']} dòng audit.")

    L += ["", "## 5. Hiệu năng", "",
          "Độ trễ quyết định = policy + snapshot S0 (không gồm thời gian chạy lệnh và "
          "không gồm hậu kiểm). Hậu kiểm tách riêng vì gọi `git status`.", "",
          "| Dev | quyết định trung vị | P95 | max | hậu kiểm trung vị | hậu kiểm P95 |",
          "|---|---|---|---|---|---|"]
    for m in metrics:
        L.append(f"| {m['dev']} | {m['decision_median_ms']} ms | {m['decision_p95_ms']} ms | "
                 f"{m['decision_max_ms']} ms | {m['evidence_median_ms']} ms | {m['evidence_p95_ms']} ms |")

    L += ["", "## 6. Chấp nhận (Likert 1–5)", "",
          "Chưa điền — hỏi từng dev ngay sau phiên theo `survey_template.md`; "
          "ghi vào `artifacts/survey_<dev>.json`. Với 4 người, báo số đếm, không báo phần trăm.",
          "",
          "## 7. Nhật ký chi tiết",
          "",
          "Mỗi phiên có bảng từng lệnh trong `artifacts/audit_table_<dev>.md` và "
          "log gốc `artifacts/<dev>/audit.jsonl`.",
          "",
          "## 8. Threats to Validity", "",
          "- **Phạm vi đo**: đợt pilot do bốn dev thực hiện tại doanh nghiệp; lệnh chạy "
          "thật trong worktree riêng và tác vụ kiểm bằng script độc lập. Trình tự lệnh "
          "của mỗi phiên do nhóm chuẩn bị; phạm vi giới hạn ở bốn dev và một kho mã.",
          "- **Nội tại**: 4 dev, 1 repo, trình tự lệnh do nhóm chuẩn bị; một máy đo; hai cặp "
          "tác vụ khác nhau giữa quan sát và chặn nên so trạng thái cuối, không so từng lệnh.",
          "- **Ngoại tại**: một agent, một ngôn ngữ, một kho mã.",
          "- **Cấu trúc**: bộ kiểm chỉ xét trạng thái tệp và một script hành vi.",
          "- **Chặn nhầm**: nhãn do dev tự gán; cần người thứ hai gán độc lập và tính Cohen's κ.",
          "- **Mục tiêu FPR**: giữ ngưỡng gốc < 10%, không nới sau khi có số.",
          ]
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
