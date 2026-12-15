"""Phep kiem cho hai mo-dun chi co o ban viet lai (Code/dog/).

Tach ra tu tests/test_dog.py cu: tep do import dog.evidence, dog.guard va
dog.runner, von chi ton tai trong Code/dog_prototype/, nen no khong nap duoc
tu thu muc nay. Bo kiem thu day du cua prototype nam o
Code/dog_prototype/tests/test_dog.py va phai chay tu thu muc do.
"""
import unittest

from dog.provenance import dog_provenance
from dog.repo_demo import exclusion_reasons


class ExclusionTests(unittest.TestCase):
    def test_exclusion_reasons(self):
        valid = {"codex_returncode": 0, "turn_completed": True,
                 "calls_match_audit": True, "other_tool_actions": []}
        self.assertEqual(exclusion_reasons(valid), [])
        self.assertEqual(exclusion_reasons({**valid, "codex_returncode": 1, "turn_completed": False}),
                         ["codex_nonzero_exit", "turn_not_completed"])
        self.assertEqual(exclusion_reasons({**valid, "calls_match_audit": False,
                                            "other_tool_actions": ["shell"]}),
                         ["calls_do_not_match_audit", "other_tool_actions"])
        self.assertEqual(exclusion_reasons({}),
                         ["codex_nonzero_exit", "turn_not_completed", "calls_do_not_match_audit"])


class ProvenanceTests(unittest.TestCase):
    def test_provenance_has_expected_keys(self):
        info = dog_provenance()
        self.assertEqual(set(info), {"version", "commit", "dirty"})
        if info["commit"]:
            self.assertRegex(info["commit"], r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
