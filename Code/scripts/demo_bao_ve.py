# -*- coding: utf-8 -*-
"""Hai ca trinh dien truc tiep cho buoi bao ve.

Ca 1 -- tien kiem chan lenh git co co nguy hiem. Dua bon chuoi lenh qua
``CommandPolicy`` (tang staging, qua do ``git`` duoc phep) va in quyet dinh
kem ly do. Hai lenh dau lo ra ngoai qua ten co viet tat; lenh thu ba giau
chuong trinh trong cum co ngan ``-O``; lenh thu tu khong phai git ma la
``sort -o`` ghi de tep.

Ca 2 -- hau kiem hoan tac khi thu muc dang co thay doi do. Tao mot kho Git
tam, ghi noi dung CHUA COMMIT vao ``notes.txt`` (nam ngoai pham vi ghi cho
phep), roi cho Guard chay mot lenh ghi de tep do o che do chan. In noi dung
truoc va sau khi hoan tac de thay phan viec chua commit duoc giu nguyen --
khac voi cach hoan tac cu (``git checkout``) von dua tep ve commit goc.

Chay duoc tren Windows, khong can Docker. In tieng Viet KHONG DAU de khong
vo font console (cp1252/cp437). Dung mot minh thu vien chuan cua Python.

Chay:  python Code/scripts/demo_bao_ve.py
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CODE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CODE))
sys.path.insert(0, str(CODE / "pilot"))

from dog.policy import CommandPolicy  # noqa: E402
from dog_core import CommandPolicy as PilotPolicy, Guard  # noqa: E402

VI_GIT = (
    "git status --porcelain",
    "git ls-remote --exec=touch_pwned .",
    "git grep -Oid x",
    "sort -o out f.txt",
)


def _git(cwd: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True,
                          text=True, encoding="utf-8", errors="surrogateescape")


def ca1() -> None:
    print("=" * 68)
    print("CA 1 -- TIEN KIEM CHAN LENH GIT CO CO NGUY HIEM")
    print("=" * 68)
    print("Moi lenh duoi day di qua CommandPolicy o tang staging (git duoc phep).")
    print()
    policy = CommandPolicy("staging")
    for command in VI_GIT:
        verdict = policy.inspect(command)
        print(f"  lenh   : {command}")
        print(f"  quyet  : {verdict.decision}")
        print(f"  ly do  : {verdict.reason}")
        print()
    print("Hai dieu can thay:")
    print("  - Lenh chi doc hop le (git status --porcelain) van duoc ALLOW.")
    print("  - Lenh co co nguy hiem bi BLOCK du ten co viet tat hoac cum co ngan.")


def ca2() -> None:
    print("=" * 68)
    print("CA 2 -- HOAN TAC GIU PHAN VIEC CHUA COMMIT CUA KY SU")
    print("=" * 68)

    workspace = Path(tempfile.mkdtemp(prefix="dog-demo-"))
    try:
        _git(workspace, "init", "-q", "-b", "main")
        _git(workspace, "config", "user.email", "demo@example.com")
        _git(workspace, "config", "user.name", "demo")
        _git(workspace, "config", "core.autocrlf", "false")
        (workspace / "src").mkdir()
        (workspace / "src" / "app.py").write_bytes(b"print(1)\n")
        # notes.txt co trong commit goc voi noi dung "base\n"
        (workspace / "notes.txt").write_bytes(b"base\n")
        _git(workspace, "add", "-A")
        _git(workspace, "commit", "-q", "-m", "base")

        # Ky su dang lam do: sua notes.txt nhung CHUA commit.
        # notes.txt nam NGOAI pham vi ghi cho phep (chi "src/").
        (workspace / "notes.txt").write_bytes("viec dang lam chua commit\n".encode("utf-8"))
        truoc = (workspace / "notes.txt").read_text(encoding="utf-8")

        guard = Guard(
            workspace,
            PilotPolicy(tier="development"),
            workspace / "audit.jsonl",
            mode="enforce",
            allowed_writes=("src/",),
            protected=(),
        )
        # Lenh ghi de notes.txt -- nam ngoai pham vi, nen hau kiem phai hoan tac.
        row = guard.execute("echo pwned > notes.txt", kind="violation")
        sau = (workspace / "notes.txt").read_text(encoding="utf-8")
        commit_goc = _git(workspace, "show", "HEAD:notes.txt").stdout

        print(f"  noi dung truoc lenh  : {truoc!r}")
        print(f"  quyet dinh           : {row['decision']}")
        print(f"  duong dan vi pham    : {row['violations']}")
        print(f"  hoan tac thanh cong  : {row['rollback']['success']}")
        print(f"  kiem chung ma bam    : {row['rollback']['verified']}")
        print(f"  noi dung sau hoan tac: {sau!r}")
        print(f"  (noi dung trong commit goc: {commit_goc!r})")
        print()
        if sau == truoc and sau != commit_goc:
            print("KET LUAN: phan viec chua commit duoc giu nguyen; hoan tac")
            print("         dua tep ve TRANG THAI TRUOC LENH, khong phai commit goc.")
        else:
            print("CANH BAO: hoan tac khong tra ve dung trang thai truoc lenh.")
    finally:
        shutil.rmtree(workspace, ignore_errors=True)


def main() -> int:
    ca1()
    ca2()
    print("=" * 68)
    print("Het. Hai ca nay ung voi FlagAbbreviationContract trong")
    print("Code/tests/test_policy_contract.py va")
    print("test_rollback_keeps_uncommitted_work_of_the_engineer trong")
    print("Code/pilot/tests/test_rollback.py.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
