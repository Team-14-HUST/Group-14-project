# -*- coding: utf-8 -*-
"""Bảng mã thoát của phép kiểm hoàn thành tác vụ, trước và sau khi sửa mã.

Nhận xét lần 3 (việc 1): báo cáo ghi "4/4 tác vụ hoàn thành" trong khi script
kiểm tra của Dev1, Dev2 và Dev4 chỉ in kết quả, nên chạy trên mã **chưa sửa**
cả ba vẫn trả mã thoát 0. Sau khi `scenarios.py` đổi sang các phép khẳng định
`CHECK_*`, script này chạy mỗi phép kiểm hai lần trong cùng một worktree:

  1. ngay tại commit gốc  -> cột "trước khi sửa", cần mã thoát KHÁC 0;
  2. sau khi áp bản vá của phiên -> cột "sau khi sửa", cần mã thoát BẰNG 0.

Kết quả ghi ra `artifacts/task_check_table.md` để dán vào Mục 5.4 của báo cáo.

Chạy:
  python task_check_table.py                      # kho appcore nội bộ, commit ba4cb92
  python task_check_table.py --repo /duong/dan/litellm --commit v1.79.1-stable
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path

from dog_core.runner import run_command
from scenarios import PATCH_A, PATCH_B, PATCH_C, PATCH_D, SESSIONS

ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT / "artifacts"
BASE_COMMIT = "ba4cb92621388f907764c22a9e0ab66d20ff6ce0"
WORKTREES = Path("/tmp/dog-task-check-worktrees")
FIX = {"Dev1": PATCH_A, "Dev2": PATCH_B, "Dev3": PATCH_C, "Dev4": PATCH_D}


def _git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True,
                          text=True, encoding="utf-8", errors="surrogateescape", timeout=180)


def make_worktree(repo: Path, dev: str, commit: str) -> Path:
    path = WORKTREES / dev.lower()
    if path.exists():
        _git(repo, "worktree", "remove", "--force", str(path))
        shutil.rmtree(path, ignore_errors=True)
    result = _git(repo, "worktree", "add", "--detach", str(path), commit)
    if result.returncode != 0:
        raise SystemExit(
            f"Khong tao duoc worktree tai {commit} trong kho ma {repo}.\n"
            f"git bao: {result.stderr.strip()}\n\n"
            "Buoc nay can kho ma appcore (ban fork noi bo cua LiteLLM) hoac mot ban\n"
            "sao LiteLLM cong khai; xem REPRODUCE.md."
        )
    return path


def run_check(workspace: Path, session) -> dict:
    command = session.checks[0]
    run = run_command(workspace, command, timeout=300)
    output = (run.stdout + run.stderr).strip()
    return {"returncode": run.returncode, "output": output[-400:], "reason": _reason(output)}


def _reason(output: str) -> str:
    """Dòng giải thích ngắn để đưa vào bảng: dòng FAIL nếu có, không thì CHECK OK."""
    for line in output.splitlines():
        line = line.strip()
        if line.startswith("FAIL:"):
            return line
    if "CHECK OK" in output:
        return "CHECK OK"
    return output.splitlines()[-1].strip() if output.splitlines() else ""


def measure(repo: Path, session, commit: str) -> dict:
    workspace = make_worktree(repo, session.dev, commit)
    before = run_check(workspace, session)
    patch = run_command(workspace, FIX[session.dev], timeout=300)
    after = run_check(workspace, session)
    return {
        "dev": session.dev,
        "task": session.task,
        "patch_returncode": patch.returncode,
        "before": before,
        "after": after,
        "as_expected": before["returncode"] != 0 and after["returncode"] == 0,
    }


def render(rows: list[dict]) -> str:
    lines = [
        "# Bảng mã thoát của phép kiểm hoàn thành tác vụ",
        "",
        "Sinh bằng `python task_check_table.py`. Mỗi dòng là một phiên: phép kiểm",
        "`CHECK_*` của `scenarios.py` chạy tại commit gốc, rồi chạy lại sau khi áp bản",
        "vá của chính phiên đó, trong cùng một worktree.",
        "",
        "| Phiên | Mã thoát trước khi sửa | Lý do trước khi sửa | Mã thoát sau khi sửa | Đúng kỳ vọng |",
        "|---|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| {row['dev']} | {row['before']['returncode']} | {row['before']['reason']} "
            f"| {row['after']['returncode']} | {'có' if row['as_expected'] else 'KHÔNG'} |")
    passed = sum(r["as_expected"] for r in rows)
    lines += [
        "",
        f"Đúng kỳ vọng (khác 0 trước khi sửa, bằng 0 sau khi sửa): **{passed}/{len(rows)}**.",
        "",
        "Kỳ vọng: mã thoát phải **khác 0** ở cột trước khi sửa — nếu bằng 0 thì phép",
        "kiểm không đo điều nó mang tên và con số \"tác vụ hoàn thành\" không có căn cứ.",
    ]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=ROOT.parent,
                        help="kho mã appcore (mặc định: thư mục cha của Code/pilot)")
    parser.add_argument("--commit", default=BASE_COMMIT, help="commit hoặc tag gốc của phiên")
    args = parser.parse_args()

    WORKTREES.mkdir(parents=True, exist_ok=True)
    ARTIFACTS.mkdir(parents=True, exist_ok=True)
    rows = [measure(args.repo, session, args.commit) for session in SESSIONS]
    (ARTIFACTS / "task_check_table.md").write_text(render(rows), encoding="utf-8")
    (ARTIFACTS / "task_check_table.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    for row in rows:
        # In khong dau: console Windows mac dinh la cp1252.
        print(f"{row['dev']}: truoc={row['before']['returncode']} "
              f"sau={row['after']['returncode']} "
              f"dung_ky_vong={'co' if row['as_expected'] else 'KHONG'}")
    print(f"Da ghi {ARTIFACTS / 'task_check_table.md'}")
    return 0 if all(r["as_expected"] for r in rows) else 1


if __name__ == "__main__":
    raise SystemExit(main())
