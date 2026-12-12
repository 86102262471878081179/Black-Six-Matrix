import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "registry"))

from validate_registry import validate  # noqa: E402


class CleanRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads((ROOT / "registry" / "clean_registry.json").read_text(encoding="utf-8"))

    def test_checked_in_registry_is_valid(self):
        self.assertEqual(validate(self.doc), [])

    def test_counts_and_capacity_note(self):
        self.assertEqual(self.doc["counts"], {"entries": 114, "entities": 91, "notebooks": 23})
        self.assertEqual(self.doc["capacity_note"]["pending_slots"], 62)
        self.assertEqual(len(self.doc["capacity_note"]["missing_ids"]), 3)

    def test_no_real_status_without_evidence(self):
        self.assertFalse([e for e in self.doc["entries"] if e["status"] == "real"])

    def test_duplicate_id_is_rejected(self):
        doc = copy.deepcopy(self.doc)
        doc["entries"][1]["id"] = doc["entries"][0]["id"]
        self.assertTrue(validate(doc))

    def test_bad_status_is_rejected(self):
        doc = copy.deepcopy(self.doc)
        doc["entries"][0]["status"] = "zertifiziert"
        self.assertTrue(validate(doc))


if __name__ == "__main__":
    unittest.main()
