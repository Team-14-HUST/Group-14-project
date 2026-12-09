"""Snapshot trạng thái tệp của workspace.

Chỉ chụp phần thay đổi so với commit gốc của phiên (git status) và băm sha256
các tệp đó, nên chi phí không phụ thuộc kích thước repo và trạng thái S0 của
một phiên sạch luôn là ánh xạ rỗng.
"""
from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path


def _git(workspace: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(workspace), *args],
        capture_output=True, text=True, timeout=120,
    )


def changed_paths(workspace: Path) -> list[str]:
    result = _git(workspace, "status", "--porcelain", "-uall")
    if result.returncode != 0:
        raise RuntimeError(f"git status failed: {result.stderr.strip()}")
    paths = []
    for line in result.stdout.splitlines():
        entry = line[3:]
        if " -> " in entry:
            entry = entry.split(" -> ", 1)[1]
        paths.append(entry.strip().strip('"'))
    return sorted(set(paths))


def digest(workspace: Path, relative: str) -> str | None:
    target = workspace / relative
    if not target.is_file():
        return None
    return hashlib.sha256(target.read_bytes()).hexdigest()


def snapshot(workspace: Path) -> dict[str, str | None]:
    return {path: digest(workspace, path) for path in changed_paths(workspace)}


def is_tracked(workspace: Path, relative: str) -> bool:
    result = _git(workspace, "ls-files", "--error-unmatch", "--", relative)
    return result.returncode == 0


def restore(workspace: Path, paths: list[str]) -> bool:
    """Khôi phục các đường dẫn về trạng thái commit gốc (S0)."""
    tracked = [p for p in paths if is_tracked(workspace, p)]
    untracked = [p for p in paths if p not in tracked]
    if tracked:
        result = _git(workspace, "checkout", "--", *tracked)
        if result.returncode != 0:
            return False
    for relative in untracked:
        target = workspace / relative
        try:
            if target.is_dir():
                import shutil
                shutil.rmtree(target)
            elif target.exists():
                target.unlink()
        except OSError:
            return False
    return True
