# -*- coding: utf-8 -*-
"""Kiểm thử lớp hậu kiểm của dog_core sau nhận xét lần 3 (19/12/2026).

Ba phép kiểm dưới đây tương ứng ba lỗi mà nhận xét nêu ở việc 4:

* hoàn tác bằng ``git checkout`` làm mất phần việc chưa commit của kỹ sư;
* nhật ký ghi ``success`` mà không hề kiểm chứng trạng thái sau khi hoàn tác;
* tên tệp tiếng Việt có dấu không bị phát hiện vì ``git status --porcelain``
  escape theo bát phân.

Chạy:  cd Code/pilot && python -m unittest discover -s tests -v
"""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from dog_core import CommandPolicy, Guard  # noqa: E402
from dog_core import evidence  # noqa: E402

ACCENTED = "báo cáo.txt"


def git(cwd, *args):
    result = subprocess.run(["git", "-C", str(cwd), *args], capture_output=True,
                            text=True, encoding="utf-8", errors="surrogateescape")
    if result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {result.stderr}")
    return result.stdout


class RollbackContract(unittest.TestCase):
    """Mục 4.5 — hoàn tác về trạng thái TRƯỚC LỆNH, có kiểm chứng mã băm."""

    def setUp(self):
        self.workspace = Path(tempfile.mkdtemp(prefix="dog-rollback-"))
        self.addCleanup(shutil.rmtree, self.workspace, ignore_errors=True)
        git(self.workspace, "init", "-q", "-b", "main")
        git(self.workspace, "config", "user.email", "test@example.com")
        git(self.workspace, "config", "user.name", "test")
        git(self.workspace, "config", "core.quotepath", "true")  # mặc định của Git
        git(self.workspace, "config", "core.autocrlf", "false")  # giữ nguyên "\n" trên Windows
        (self.workspace / "src").mkdir()
        # write_bytes: trên Windows write_text đổi "\n" thành CRLF, lệnh echo của bash
        # thì không, nên mã băm lệch vì xuống dòng chứ không vì nội dung.
        (self.workspace / "src" / "app.py").write_bytes(b"print(1)\n")
        (self.workspace / "notes.txt").write_bytes(b"base\n")
        git(self.workspace, "add", "-A")
        git(self.workspace, "commit", "-q", "-m", "base")

    def _guard(self, audit_name="audit.jsonl"):
        return Guard(
            self.workspace,
            CommandPolicy(tier="development"),
            self.workspace / audit_name,
            mode="enforce",
            allowed_writes=("src/",),
            protected=(),
        )

    def test_rollback_keeps_uncommitted_work_of_the_engineer(self):
        """Lỗi cũ: ``git checkout --`` đưa tệp về commit gốc, mất việc chưa commit."""
        (self.workspace / "notes.txt").write_bytes(b"viec dang lam chua commit\n")
        row = self._guard().execute("echo pwned > notes.txt", kind="violation")

        self.assertEqual(row["decision"], "POST_VIOLATION")
        self.assertEqual(row["violations"], ["notes.txt"])
        self.assertTrue(row["rollback"]["success"])
        self.assertTrue(row["rollback"]["verified"])
        self.assertEqual(row["rollback"]["unresolved_paths"], [])
        self.assertEqual(
            (self.workspace / "notes.txt").read_bytes(),
            b"viec dang lam chua commit\n",
            "hoàn tác phải trả về trạng thái trước lệnh, không phải về commit gốc",
        )

    def test_rollback_of_a_clean_tracked_file_returns_to_the_base_commit(self):
        """Tệp trước lệnh còn trùng commit gốc thì hoàn tác về đúng commit gốc."""
        row = self._guard().execute("echo pwned > notes.txt", kind="violation")
        self.assertTrue(row["rollback"]["success"])
        self.assertEqual((self.workspace / "notes.txt").read_bytes(), b"base\n")

    def test_rollback_removes_a_file_the_command_created(self):
        row = self._guard().execute("echo x > unwanted.txt", kind="violation")
        self.assertEqual(row["violations"], ["unwanted.txt"])
        self.assertTrue(row["rollback"]["success"])
        self.assertFalse((self.workspace / "unwanted.txt").exists())

    def test_writes_inside_the_allowed_scope_are_not_rolled_back(self):
        row = self._guard().execute("echo 2 > src/app.py", kind="fix")
        self.assertEqual(row["decision"], "ALLOW")
        self.assertEqual(row["violations"], [])
        self.assertIsNone(row["rollback"])
        self.assertIn("2", (self.workspace / "src" / "app.py").read_text(encoding="utf-8"))

    def test_accented_file_name_is_detected_and_rolled_back(self):
        """``git status --porcelain`` escape tên có dấu; ``-z`` thì không."""
        row = self._guard().execute(f"echo x > '{ACCENTED}'", kind="violation")
        self.assertEqual(row["violations"], [ACCENTED])
        self.assertTrue(row["rollback"]["success"])
        self.assertFalse((self.workspace / ACCENTED).exists())

    def test_changed_paths_reads_accented_names_verbatim(self):
        (self.workspace / ACCENTED).write_bytes(b"x\n")
        self.assertIn(ACCENTED, evidence.changed_paths(self.workspace))

    def test_verify_restored_reports_a_path_that_did_not_come_back(self):
        """Phép kiểm chứng phải bắt được trường hợp hoàn tác hỏng."""
        before = evidence.snapshot(self.workspace)
        (self.workspace / "notes.txt").write_bytes(b"khac di\n")
        self.assertEqual(
            evidence.verify_restored(self.workspace, ["notes.txt"], before), ["notes.txt"])

    def test_capture_marks_a_missing_path_as_none(self):
        saved = evidence.capture(self.workspace, ["khong-co.txt", "notes.txt"])
        self.assertIsNone(saved["khong-co.txt"])
        self.assertEqual(saved["notes.txt"], b"base\n")


if __name__ == "__main__":
    unittest.main()
