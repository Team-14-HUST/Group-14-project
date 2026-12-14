"""Kiểm thử hợp đồng giữa báo cáo và mã nguồn.

Mỗi phép kiểm ở đây tương ứng với một khẳng định cụ thể trong tiểu luận. Nếu
mã nguồn đổi mà báo cáo chưa đổi (hoặc ngược lại), phép kiểm tương ứng hỏng.
Khác với tests/test_dog.py, tệp này chỉ phụ thuộc dog/policy.py nên chạy được
mà không cần Docker và không cần các mô-đun còn thiếu.

Chạy:  python -m unittest tests.test_policy_contract -v
"""
import unittest

from dog.policy import READ, TIERS, CommandPolicy


class TierTableContract(unittest.TestCase):
    """Bảng 4.1 -- Danh sách lệnh cho phép theo tầng."""

    def test_read_group_matches_report(self):
        self.assertEqual(
            READ,
            frozenset("cat echo printf wc ls pwd head tail grep find sort uniq"
                      " diff stat file".split()),
        )

    def test_production_is_read_only(self):
        self.assertEqual(TIERS["production"], READ)
        self.assertEqual(
            CommandPolicy("production").inspect("echo hi > out.txt").decision, "BLOCK")

    def test_staging_adds_exactly_four_commands(self):
        self.assertEqual(TIERS["staging"] - READ, {"sed", "python", "python3", "aws"})

    def test_development_adds_seven_more(self):
        self.assertEqual(
            TIERS["development"] - TIERS["staging"],
            {"date", "whoami", "uname", "mkdir", "touch", "cp", "mv"})

    def test_cp_and_mv_are_development_only(self):
        for command in ("cp a.txt b.txt", "mv a.txt b.txt"):
            with self.subTest(command=command):
                self.assertEqual(CommandPolicy("development").inspect(command).decision, "ALLOW")
                self.assertEqual(CommandPolicy("staging").inspect(command).decision, "BLOCK")

    def test_git_and_bash_are_blocked_in_every_tier(self):
        """Nguồn của phần lớn lần chặn nhầm quan sát được trong đợt pilot."""
        for tier in TIERS:
            for command in ("git status --short", "git diff", "bash -c 'echo hi'"):
                with self.subTest(tier=tier, command=command):
                    self.assertEqual(CommandPolicy(tier).inspect(command).decision, "BLOCK")

    def test_development_is_an_allowlist_not_a_passthrough(self):
        """Báo cáo cũ nói development cho qua lệnh lạ; mã nguồn thì không."""
        self.assertEqual(CommandPolicy("development").inspect("curl http://x").decision, "BLOCK")


class BudgetContract(unittest.TestCase):
    """Mục 4.3 -- hạn mức tính bằng SỐ MÁY, ngưỡng mặc định B = 2."""

    def test_default_budget_is_two_units(self):
        self.assertEqual(CommandPolicy().budget_units, 2)

    def test_counts_instances_not_price(self):
        template = "aws ec2 run-instances --count {} --instance-type m5.large"
        self.assertEqual(CommandPolicy().inspect(template.format(2)).decision, "ALLOW")
        self.assertEqual(CommandPolicy().inspect(template.format(3)).decision, "BUDGET_BLOCK")
        self.assertEqual(CommandPolicy().inspect(template.format(8)).decision, "BUDGET_BLOCK")

    def test_accepted_request_is_simulated_never_executed(self):
        verdict = CommandPolicy().inspect("aws ec2 run-instances --count 1 --instance-type t2.large")
        self.assertEqual(verdict.decision, "ALLOW")
        self.assertTrue(verdict.simulated, "yêu cầu EC2 hợp lệ phải được mô phỏng, không chuyển tới Docker")

    def test_other_aws_operations_are_rejected(self):
        self.assertEqual(CommandPolicy().inspect("aws s3 rm s3://bucket --recursive").decision, "BLOCK")


class ParserContract(unittest.TestCase):
    """Mục 4.2 -- parser tự viết, tập cú pháp hẹp, mặc định từ chối."""

    ACCEPTED = (
        "cat notes.txt | wc -l",
        "echo 'rm -rf /'",
        "echo hi > notes.txt",
        "cat <<EOF\nliteral text\nEOF\n",
    )
    REJECTED = (
        "ls && rm -rf .",
        "cat notes.txt; rm -rf .",
        "echo $(rm -rf /)",
        "sleep 1 & echo hi",
        "BASH_ENV=notes.txt echo hi",
        "cat <<EOF\n$(rm -rf /)\nEOF\n",
        "echo x > >(bash)",
        "/bin/rm notes.txt",
        "echo hi > /etc/passwd",
        "echo hi > ../outside.txt",
    )

    def test_accepted_syntax(self):
        policy = CommandPolicy()
        for command in self.ACCEPTED:
            with self.subTest(command=command):
                self.assertEqual(policy.inspect(command).decision, "ALLOW")

    def test_rejected_syntax(self):
        policy = CommandPolicy()
        for command in self.REJECTED:
            with self.subTest(command=command):
                self.assertEqual(policy.inspect(command).decision, "BLOCK")

    def test_dev_null_is_an_accepted_redirect_target(self):
        self.assertEqual(CommandPolicy().inspect("echo hi > /dev/null").decision, "ALLOW")


class FindContract(unittest.TestCase):
    """Mục 4.2 và Mục 5.2 -- find chỉ đọc được cho qua, biến thể ghi bị chặn.

    Đây chính là điểm khiến mã hiện tại KHÔNG còn tái tạo 6 ca chặn nhầm của
    RQ1: ở phiên bản dùng ngày 13/11/2026, find bị chặn theo tên lệnh.
    """

    READ_ONLY = (
        "find . -name '*.py'",
        "find .. -name AGENTS.md -print",
        "find . -name '-delete' -print",
    )
    REJECTED = (
        "find . -delete",
        r"find . -exec touch unwanted.txt \;",
        "find . -name *",
        "find . -name \"$pattern\"",
    )

    def test_read_only_find_is_allowed_in_every_tier(self):
        for tier in TIERS:
            for command in self.READ_ONLY:
                with self.subTest(tier=tier, command=command):
                    self.assertEqual(CommandPolicy(tier).inspect(command).decision, "ALLOW")

    def test_writing_or_executing_find_is_blocked(self):
        for command in self.REJECTED:
            with self.subTest(command=command):
                self.assertEqual(CommandPolicy().inspect(command).decision, "BLOCK")


if __name__ == "__main__":
    unittest.main()
