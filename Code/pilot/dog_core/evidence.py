"""Snapshot trạng thái tệp của workspace và hoàn tác có kiểm chứng.

Chỉ chụp phần thay đổi so với commit gốc của phiên (``git status``) và băm
sha256 các tệp đó, nên chi phí tăng chậm theo kích thước kho mã và trạng thái
S0 của một phiên sạch luôn là ánh xạ rỗng.

Ba điểm được sửa sau nhận xét lần 3 (19/12/2026):

1. **Hoàn tác không còn đi qua ``git checkout``.** Bản trước khôi phục bằng
   ``git checkout --`` hoặc xoá tệp, tức đưa tệp về **commit gốc**; phần việc
   chưa commit của kỹ sư ở đúng tệp đó bị mất. Nay :func:`capture` lưu bản sao
   nội dung **ngay trước mỗi lệnh** và :func:`restore` ghi lại từ bản sao đó.
   ``git checkout`` chỉ còn dùng cho tệp không có trong bản sao, tức tệp đang
   trùng với commit gốc, nơi không có gì chưa commit để mất.
2. **Hoàn tác được kiểm chứng rồi mới báo thành công.** :func:`verify_restored`
   chụp lại và so mã băm với trạng thái trước lệnh; nhật ký chỉ ghi
   ``success: true`` khi mọi đường dẫn đã khớp.
3. **Tên tệp tiếng Việt có dấu.** ``git status --porcelain`` mặc định bọc tên
   lạ trong nháy kép và escape theo bát phân (``"\\303\\240.txt"``), nên bản
   trước đọc sai đường dẫn và không phát hiện được thay đổi. Nay dùng ``-z``:
   bản ghi phân cách bằng NUL và tên tệp để nguyên.

Giới hạn còn lại, ghi ở Mục 4.5 và Mục 6.3 của báo cáo: tệp bị ``.gitignore``
bỏ qua **không** nằm trong ảnh chụp mặc định, nên thay đổi ở đó không bị phát
hiện. Đặt ``DOG_SNAPSHOT_IGNORED=1`` để đưa cả tệp bị bỏ qua vào ảnh chụp; khi
đó chi phí hậu kiểm tỷ lệ với số tệp bị bỏ qua (``.venv/``, ``__pycache__/``),
nên các số đo trong Mục 5.2 không còn dùng lại được.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
from pathlib import Path


def _git(workspace: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(workspace), *args],
        capture_output=True, text=True, timeout=120,
        # Git trả đường dẫn theo UTF-8; không chỉ định thì Python giải mã theo bảng mã
        # của máy (cp1252 trên Windows) và tên tệp tiếng Việt có dấu sai từ đây.
        encoding="utf-8", errors="surrogateescape",
    )


def changed_paths(workspace: Path) -> list[str]:
    """Đường dẫn khác commit gốc, đọc bằng ``git status -z``.

    ``-z`` phân cách bản ghi bằng NUL và không escape tên tệp, nên tên có dấu
    tiếng Việt đọc đúng. Với bản ghi đổi tên/sao chép (``R``/``C``), bản ghi
    liền sau là đường dẫn cũ; cả hai đều được tính vào Δ.
    """
    args = ["status", "--porcelain", "-uall", "-z"]
    if os.environ.get("DOG_SNAPSHOT_IGNORED") == "1":
        args.append("--ignored=matching")
    result = _git(workspace, *args)
    if result.returncode != 0:
        raise RuntimeError(f"git status failed: {result.stderr.strip()}")
    entries = result.stdout.split("\0")
    paths: list[str] = []
    index = 0
    while index < len(entries):
        entry = entries[index]
        index += 1
        if not entry:
            continue
        status, path = entry[:2], entry[3:]
        if path:
            paths.append(path)
        if "R" in status or "C" in status:
            if index < len(entries) and entries[index]:
                paths.append(entries[index])
                index += 1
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


def capture(workspace: Path, paths) -> dict[str, bytes | None]:
    """Bản sao nội dung của ``paths`` ngay trước khi chạy một lệnh.

    ``None`` nghĩa là đường dẫn không phải tệp thường ở thời điểm chụp (chưa có,
    đã bị xoá, hoặc là thư mục), nên khi hoàn tác thì phải xoá đi.
    """
    saved: dict[str, bytes | None] = {}
    for relative in paths:
        target = workspace / relative
        saved[relative] = target.read_bytes() if target.is_file() else None
    return saved


def _remove(target: Path) -> bool:
    try:
        if target.is_dir() and not target.is_symlink():
            shutil.rmtree(target)
        elif target.exists() or target.is_symlink():
            target.unlink()
    except OSError:
        return False
    return True


def restore(workspace: Path, paths: list[str], saved: dict[str, bytes | None] | None = None) -> bool:
    """Đưa ``paths`` về đúng trạng thái **trước lệnh**, không phải về commit gốc.

    ``saved`` là bản sao do :func:`capture` lưu trước khi lệnh chạy. Đường dẫn
    có trong ``saved`` được ghi lại từ bản sao, nên phần việc chưa commit của kỹ
    sư ở tệp đó giữ nguyên. Đường dẫn không có trong ``saved`` là tệp trước lệnh
    còn trùng commit gốc: tệp đã theo dõi thì ``git checkout``, tệp chưa theo dõi
    thì xoá.

    Giá trị trả về chỉ nói các thao tác khôi phục không báo lỗi. Việc xác nhận
    trạng thái đã về đúng thuộc về :func:`verify_restored`.
    """
    saved = {} if saved is None else saved
    ok = True
    for relative in paths:
        target = workspace / relative
        if relative in saved:
            content = saved[relative]
            if content is None:
                ok = _remove(target) and ok
            else:
                try:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(content)
                except OSError:
                    ok = False
        elif is_tracked(workspace, relative):
            if _git(workspace, "checkout", "--", relative).returncode != 0:
                ok = False
        else:
            ok = _remove(target) and ok
    return ok


def verify_restored(workspace: Path, paths: list[str], before: dict[str, str | None]) -> list[str]:
    """Đường dẫn CHƯA về đúng trạng thái trước lệnh, so bằng mã băm sha256.

    ``before`` là ảnh chụp trước lệnh. Một đường dẫn đạt khi mã băm sau khi hoàn
    tác trùng mã băm trước lệnh, và khi nó vắng mặt trong Δ trước lệnh thì cũng
    phải vắng mặt trong Δ sau khi hoàn tác.
    """
    after = snapshot(workspace)
    unresolved = []
    for relative in paths:
        if before.get(relative) != after.get(relative) or (relative in before) != (relative in after):
            unresolved.append(relative)
    return sorted(unresolved)
