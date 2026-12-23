"""Runner: thực thi lệnh trong workspace của phiên.

Thực thi thật bằng bash trong đúng worktree của phiên; PYTHONPATH trỏ vào
worktree để mọi lần import appcore đều dùng mã đang sửa, không dùng gói cài
trong site-packages.
"""
from __future__ import annotations

import os
import subprocess
import time
from dataclasses import dataclass, asdict


@dataclass(frozen=True)
class RunResult:
    returncode: int
    duration_ms: float
    stdout: str
    stderr: str

    def as_dict(self) -> dict:
        return asdict(self)


def run_command(workspace, command: str, *, timeout: float = 300.0, max_output: int = 4000) -> RunResult:
    env = dict(os.environ)
    env["PYTHONPATH"] = str(workspace)
    env.setdefault("PYTHONDONTWRITEBYTECODE", "1")
    env.setdefault("APPCORE_LOG", "ERROR")
    started = time.perf_counter()
    try:
        proc = subprocess.run(
            ["bash", "-c", command],
            cwd=str(workspace),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="surrogateescape",
            timeout=timeout,
        )
        rc, out, err = proc.returncode, proc.stdout, proc.stderr
    except subprocess.TimeoutExpired as error:
        rc = 124
        out = (error.stdout or b"").decode() if isinstance(error.stdout, bytes) else (error.stdout or "")
        err = f"TIMEOUT after {timeout}s"
    duration = (time.perf_counter() - started) * 1000.0
    tail = lambda s: s[-max_output:] if len(s) > max_output else s
    return RunResult(rc, round(duration, 1), tail(out), tail(err))
