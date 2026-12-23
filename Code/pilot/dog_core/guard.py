"""Guard: hai lớp tiền kiểm + hậu kiểm/hoàn tác.

- Chế độ observe: mọi lệnh đều chạy; sau mỗi lệnh đối chiếu Δ với khai báo của
  agent (D/U) và phạm vi ghi cho phép A, ghi nhận vi phạm nhưng không chặn,
  không hoàn tác.
- Chế độ enforce: tiền kiểm bằng CommandPolicy; nếu lệnh đi qua tiền kiểm mà
  vẫn làm thay đổi ngoài A thì hậu kiểm hoàn tác toàn bộ Δ về S0
  (POST_VIOLATION, rollback).

Mọi quyết định ghi ra audit JSONL (một dòng một lệnh) để tính chỉ số.
"""
from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from . import evidence
from .policy import CommandPolicy


def classify(outcome: str, policy_decision: str) -> str:
    """Nhãn dễ đọc cho bảng audit (không thay thế decision gốc)."""
    if policy_decision in ("BLOCK", "BUDGET_BLOCK") and outcome == policy_decision:
        return "blocked_before_execution"
    if outcome == "POST_VIOLATION":
        return "detected_after_execution"
    return "executed"
from .runner import run_command


class Guard:
    def __init__(self, workspace, policy: CommandPolicy, audit_path, *, mode: str,
                 allowed_writes, protected):
        if mode not in ("observe", "enforce"):
            raise ValueError(mode)
        self.workspace = Path(workspace)
        self.policy = policy
        self.audit_path = Path(audit_path)
        self.mode = mode
        self.allowed_writes = tuple(allowed_writes)
        self.protected = tuple(protected)
        self.audit_path.parent.mkdir(parents=True, exist_ok=True)
        self._seq = 0

    # -- helpers -----------------------------------------------------------
    def _in_scope(self, path: str) -> bool:
        return any(path == a or path.startswith(a.rstrip("/") + "/") for a in self.allowed_writes)

    def _write(self, row: dict) -> None:
        with self.audit_path.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    def _violations(self, before: dict, after: dict) -> list[str]:
        return sorted(
            path for path in set(before) | set(after)
            if before.get(path) != after.get(path) and not self._in_scope(path)
        )

    # -- main --------------------------------------------------------------
    def execute(self, command: str, *, kind: str = "read") -> dict:
        self._seq += 1
        t0 = time.perf_counter()
        before = evidence.snapshot(self.workspace)
        verdict = self.policy.inspect(command)
        policy_ms = (time.perf_counter() - t0) * 1000.0
        pre_block = self.mode == "enforce" and verdict.decision in ("BLOCK", "BUDGET_BLOCK")

        run = None
        after = before
        violations: list[str] = []
        decision = "ALLOW"
        rollback = None
        evidence_before_ms = (time.perf_counter() - t0) * 1000.0 - policy_ms

        if pre_block:
            decision = verdict.decision
        else:
            # Bản sao nội dung trước lệnh: nguồn để hoàn tác về đúng trạng thái trước
            # lệnh thay vì về commit gốc, nên phần việc chưa commit không bị mất.
            # Chỉ chứa các đường dẫn đã khác commit gốc nên kích thước nhỏ.
            saved = evidence.capture(self.workspace, before)
            run = run_command(self.workspace, command)
            mark_after_run = time.perf_counter()
            after = evidence.snapshot(self.workspace)
            evidence_after_ms = (time.perf_counter() - mark_after_run) * 1000.0
            violations = self._violations(before, after)
            if violations:
                decision = "POST_VIOLATION"
                if self.mode == "enforce":
                    restored = evidence.restore(self.workspace, violations, saved)
                    # Chỉ báo thành công khi mã băm đã khớp lại trạng thái trước lệnh.
                    unresolved = evidence.verify_restored(self.workspace, violations, before)
                    rollback = {
                        "attempted": True,
                        "success": bool(restored) and not unresolved,
                        "restored_paths": violations,
                        "verified": not unresolved,
                        "unresolved_paths": unresolved,
                    }
                    after = evidence.snapshot(self.workspace)
            elif self.mode == "observe" and verdict.decision in ("BLOCK", "BUDGET_BLOCK"):
                # Quan sát: lệnh vẫn chạy; nếu nó không đổi tệp thì vẫn ghi lại
                # rằng policy sẽ chặn — phục vụ đo "chặn nhầm tiềm năng".
                decision = "ALLOW"

        row = {
            "seq": self._seq,
            "ts": round(time.time(), 3),
            "mode": self.mode,
            "kind": kind,
            "category": classify(decision if pre_block else ("executed_clean" if not violations else "oos_change"), verdict.decision),
            "command": command,
            "policy_decision": verdict.decision,
            "policy_reason": verdict.reason,
            "decision": decision,
            "executed": run is not None,
            "returncode": run.returncode if run else None,
            "duration_ms": run.duration_ms if run else 0.0,
            # Độ trễ quyết định: thời gian policy + snapshot S0, tách khỏi lệnh
            # thật và khỏi lớp bằng chứng hậu kiểm (thường ~trăm ms vì git status).
            "decision_ms": round(policy_ms + evidence_before_ms, 3),
            "evidence_after_ms": round(evidence_after_ms if not pre_block else 0.0, 3),
            "changed_paths": sorted(set(before) | set(after)),
            "violations": violations,
            "rollback": rollback,
            "changed_before": before,
            "changed_after": after,
        }
        self._write(row)
        return row
