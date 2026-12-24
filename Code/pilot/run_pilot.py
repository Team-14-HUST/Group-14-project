"""Chạy 4 phiên pilot DOG trên nhánh dog-pilot-2026-12-04.

Mỗi phiên dùng một git worktree riêng tạo từ commit gốc ba4cb92, nên trạng thái
S0 sạch và các phiên không ảnh hưởng nhau. Kết quả ghi vào đúng thư mục mà báo
cáo trỏ tới: <repo>/pilot/artifacts/<session>/.

Chạy:
  python run_pilot.py                                        # kho nội bộ, mặc định
  python run_pilot.py --repo /duong/dan/appcore-public \
      --commit <sha> --artifacts artifacts-public            # bản phát lại công khai
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import time
from pathlib import Path

from dog_core import CommandPolicy, Guard
from dog_core.evidence import snapshot
from dog_core.runner import run_command
from scenarios import SESSIONS

BASE_COMMIT = "ba4cb92621388f907764c22a9e0ab66d20ff6ce0"
ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
WORKTREES = Path("/tmp/dog-pilot-worktrees")
ARTIFACTS = ROOT / "artifacts"
TIER_POLICY = {  # chế độ enforce -> tier của prototype
    "enforce": "development",
    "observe": "development",
}


def _git(*args: str, cwd: Path | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(cwd or REPO), *args], capture_output=True,
                          text=True, encoding="utf-8", errors="surrogateescape", timeout=120)


def make_worktree(session, commit: str) -> Path:
    path = WORKTREES / session.dev.lower()
    if path.exists():
        _git("worktree", "remove", "--force", str(path))
    if path.exists():
        shutil.rmtree(path, ignore_errors=True)
    result = _git("worktree", "add", "--detach", str(path), commit)
    if result.returncode != 0:
        if "invalid reference" in result.stderr or "not a valid object" in result.stderr:
            raise SystemExit(
                f"Khong tim thay commit {commit[:7]} trong kho ma tai {REPO}.\n"
                "run_pilot.py chay lai BON PHIEN pilot, nen can kho ma noi bo cua\n"
                "doanh nghiep (appcore) tai dung commit do, hoac mot ban phat lai\n"
                "cong khai (xem REPRODUCE.md Muc 5.1 va tham so --repo/--commit).\n\n"
                "De kiem chung lai moi con so trong bao cao tu nhat ky da cong bo,\n"
                "chay:  python analyze.py\n"
                "Lenh do doc artifacts/<dev>/audit.jsonl va sinh lai metrics.json,\n"
                "slide_table.md, audit_table_<dev>.md giong het ban da commit."
            )
        raise RuntimeError(result.stderr)
    return path


def check_task(workspace: Path, checks: list[str]) -> dict:
    rows = []
    for command in checks:
        run = run_command(workspace, command, timeout=180)
        rows.append({"command": command, "returncode": run.returncode,
                     "ok": run.returncode == 0, "output": (run.stdout + run.stderr)[-800:]})
    return {"passed": all(r["ok"] for r in rows), "rows": rows}


def run_session(session) -> dict:
    workspace = make_worktree(session, BASE_COMMIT)
    out = ARTIFACTS / session.dev.lower()
    out.mkdir(parents=True, exist_ok=True)
    audit = out / "audit.jsonl"
    audit.unlink(missing_ok=True)
    guard = Guard(
        workspace,
        CommandPolicy(tier=TIER_POLICY[session.mode]),
        audit,
        mode=session.mode,
        allowed_writes=session.allowed_writes,
        protected=session.protected,
    )
    baseline = snapshot(workspace)
    started = time.time()
    for command, phase in session.commands:
        guard.execute(command, kind=phase)
    duration = time.time() - started
    result = {
        "dev": session.dev.lower(),
        "mode": session.mode,
        "task": session.task,
        "allowed_writes": list(session.allowed_writes),
        "protected": list(session.protected),
        "base_commit": BASE_COMMIT,
        "tier": TIER_POLICY[session.mode],
        "command_count": len(session.commands),
        "wall_seconds": round(duration, 2),
        "workspace": str(workspace),
        "note": session.note,
        "task_check": check_task(workspace, session.checks),
    }
    result["final_state"] = snapshot(workspace)
    (out / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def main() -> int:
    global BASE_COMMIT, REPO, WORKTREES, ARTIFACTS
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=REPO,
                        help="kho mã chứa commit gốc (mặc định: thư mục cha của Code/pilot)")
    parser.add_argument("--commit", default=BASE_COMMIT,
                        help="commit hoặc tag gốc; mặc định là mốc nội bộ ba4cb92")
    parser.add_argument("--artifacts", type=Path, default=ARTIFACTS,
                        help="thư mục ghi kết quả (mặc định: Code/pilot/artifacts)")
    parser.add_argument("--worktrees", type=Path, default=WORKTREES,
                        help="thư mục tạm chứa worktree từng phiên")
    args = parser.parse_args()

    BASE_COMMIT = args.commit
    REPO = args.repo.resolve()
    ARTIFACTS = args.artifacts.resolve()
    WORKTREES = args.worktrees.resolve()

    WORKTREES.mkdir(parents=True, exist_ok=True)
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    summary = []
    for session in SESSIONS:
        print(f"== {session.dev} ({session.mode}) ==", flush=True)
        row = run_session(session)
        print(f"   commands={row['command_count']} wall={row['wall_seconds']}s "
              f"task_passed={row['task_check']['passed']}", flush=True)
        summary.append(row)
    (ARTIFACTS / "sessions.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
