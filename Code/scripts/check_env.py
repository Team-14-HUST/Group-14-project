#!/usr/bin/env python3
"""Kiểm tra môi trường trước khi chạy DOG.

In ra phiên bản Python, tình trạng từng phụ thuộc, rồi kết luận máy này chạy
được tới mức nào (Mức A tối thiểu / Mức B đầy đủ) theo INSTALL.md.

    python Code/scripts/check_env.py

Mã thoát 0 nếu đạt ít nhất Mức A, 1 nếu không.
"""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from importlib.util import find_spec

OK, NO, WARN = "[ OK ]", "[FAIL]", "[WARN]"


def line(status: str, label: str, detail: str = "") -> None:
    print(f"{status} {label:<34}{detail}")


def check_python() -> bool:
    v = sys.version_info
    good = (v.major, v.minor) >= (3, 11)
    line(OK if good else NO, "Python >= 3.11", f"{platform.python_version()}")
    if not good:
        print("       -> Cần Python 3.11 trở lên. Xem INSTALL.md mục 2.")
    return good


def check_module(name: str, want: str | None, required_for: str) -> bool:
    if find_spec(name) is None:
        line(NO, f"Thư viện {name}", f"chưa cài (cần cho {required_for})")
        print(f"       -> python -m pip install {name}" + (f"=={want}" if want else ""))
        return False
    try:
        from importlib import metadata

        ver = metadata.version(name)
    except Exception:
        ver = "?"
    bad = want is not None and ver != want and ver != "?"
    line(WARN if bad else OK, f"Thư viện {name}", f"{ver}" + (f" (mong đợi {want})" if bad else ""))
    return True


def check_docker() -> bool:
    if shutil.which("docker") is None:
        line(NO, "Docker", "không có trong PATH")
        return False
    try:
        r = subprocess.run(["docker", "info"], capture_output=True, timeout=25)
    except Exception as exc:  # pragma: no cover - phụ thuộc máy
        line(NO, "Docker", f"không gọi được: {exc}")
        return False
    if r.returncode != 0:
        line(NO, "Docker daemon", "chưa chạy (docker info trả lỗi)")
        return False
    line(OK, "Docker daemon", "đang chạy")
    img = subprocess.run(
        ["docker", "image", "inspect", "python:3.12-slim-bookworm"],
        capture_output=True,
    )
    if img.returncode == 0:
        line(OK, "Image python:3.12-slim-bookworm", "đã có")
    else:
        line(WARN, "Image python:3.12-slim-bookworm", "chưa tải")
        print("       -> docker pull python:3.12-slim-bookworm")
    return True


def check_codex() -> bool:
    if shutil.which("codex") is None:
        line(WARN, "Codex CLI", "không có trong PATH (chỉ cần cho Live mode)")
        return False
    line(OK, "Codex CLI", "có trong PATH")
    return True


def check_posix() -> bool:
    posix = os.name == "posix"
    line(
        OK if posix else WARN,
        "Hệ điều hành POSIX",
        platform.platform(terse=True) + ("" if posix else "  -> Mức B không chạy đầy đủ"),
    )
    return posix


def check_not_root() -> bool:
    getuid = getattr(os, "getuid", None)
    if getuid is None:
        return True
    if getuid() == 0:
        line(WARN, "Tài khoản thường", "đang chạy dưới root -> 1 phép kiểm sẽ lỗi")
        return False
    line(OK, "Tài khoản thường", "không phải root")
    return True


def main() -> int:
    print("Kiểm tra môi trường cho DOG V1.0 — Nhóm 14, IT5440\n")

    print("--- Mức A (tối thiểu) ---")
    py = check_python()
    bl = check_module("bashlex", "0.18", "prototype RQ1")
    print("\n  Ghi chú: bộ 182 kịch bản, bộ kiểm hợp đồng và analyze.py")
    print("  không cần thư viện ngoài nào.\n")

    print("--- Mức B (đầy đủ) ---")
    posix = check_posix()
    check_not_root()
    dk = check_docker()
    cx = check_codex()
    print()

    mucA = py
    mucB = mucA and bl and posix and dk and cx

    print("=" * 56)
    if mucB:
        print("KẾT LUẬN: đạt MỨC B — chạy được mọi phép đo (xem REPRODUCE.md).")
    elif mucA:
        print("KẾT LUẬN: đạt MỨC A — chạy được 4 phép kiểm tái lập không cần Docker:")
        print("  1. cd Code && python -m unittest tests.test_policy_contract")
        print("  2. cd Code/pilot && python analyze.py")
        print("  3. cd Code/benchmark && python run_benchmark.py")
        if bl:
            print("  4. cd Code/dog_prototype && python verify_rq1_precheck.py")
        else:
            print("  4. verify_rq1_precheck.py — cần bashlex==0.18")
        print("\n  Các phép đo cần Docker/Codex: dùng Replay mode, INSTALL.md mục 6.")
    else:
        print("KẾT LUẬN: chưa đạt Mức A. Xem INSTALL.md mục 2 và 4.")
    print("=" * 56)
    return 0 if mucA else 1


if __name__ == "__main__":
    raise SystemExit(main())
