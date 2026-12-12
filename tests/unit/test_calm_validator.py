import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sparten" / "03_pruefung"))

from b6_calm_validator import B6CALMValidator  # noqa: E402


class CALMValidatorTests(unittest.TestCase):
    def setUp(self):
        self.validator = B6CALMValidator()

    def test_valid_identifier_passes(self):
        self.assertTrue(self.validator.validate_identifier("B6_SYS_CORE_01")["valid"])

    def test_lowercase_and_missing_prefix_fail(self):
        self.assertFalse(self.validator.validate_identifier("b6_sys_core")["valid"])

    def test_greek_and_operator_fail(self):
        self.assertFalse(self.validator.validate_identifier("B6_SYS_Ω")["valid"])
        self.assertFalse(self.validator.validate_identifier("B6_SYS+CORE")["valid"])

    def test_suite_counts(self):
        report = self.validator.run_suite(["B6_A", "bad"])
        self.assertEqual((report["passed"], report["failed"]), (1, 1))


if __name__ == "__main__":
    unittest.main()
