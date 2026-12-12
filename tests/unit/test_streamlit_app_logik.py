import copy
import hashlib
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    "b6_app_logik", ROOT / "sparten" / "05_oberflaeche" / "app_logik.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
ENTRIES = L.load_registry()["entries"]


class RegistryTests(unittest.TestCase):
    def test_counts_are_the_cleaned_114(self):
        c = L.registry_counts(ENTRIES)
        self.assertEqual(c["gesamt"], 114)
        self.assertEqual(c["typ"], {"entity": 91, "notebook": 23})
        self.assertEqual(c["status"], {"dokumentiert": 98, "geplant": 16})
        self.assertEqual(c["mit_beleg"], 0)

    def test_filter_by_fields(self):
        self.assertEqual(len(L.filter_entries(ENTRIES, types=["notebook"])), 23)
        self.assertEqual(len(L.filter_entries(ENTRIES, statuses=["geplant"])), 16)
        self.assertTrue(all(e["ring"] == "0"
                            for e in L.filter_entries(ENTRIES, rings=["0"])))
        self.assertEqual(L.filter_entries(ENTRIES, types=["entity"],
                                          sources=["json_86"]), [])

    def test_search_id_and_name_case_insensitive(self):
        self.assertEqual([e["id"] for e in L.filter_entries(ENTRIES, "ent-0000")],
                         ["ENT-0000"])
        self.assertTrue(L.filter_entries(ENTRIES, "integrated framework"))
        self.assertEqual(L.filter_entries(ENTRIES, "gibt-es-nicht-xyz"), [])


class WerkzeugTests(unittest.TestCase):
    def test_policy_uses_real_engine(self):
        self.assertEqual(len(L.policy_actions()), 5)
        self.assertEqual(L.policy_check("publish_secrets_publicly")["outcome"], "deny")
        self.assertEqual(L.policy_check("build_document_index")["outcome"], "allow")
        self.assertEqual(L.policy_check("unbekannte_aktion")["outcome"], "review")

    def test_hashes_match_stdlib(self):
        h = L.hash_text("b6_sys")
        self.assertEqual(h["SHA-256"], hashlib.sha256(b"b6_sys").hexdigest())
        self.assertEqual(h["SHA3-512"], hashlib.sha3_512(b"b6_sys").hexdigest())
        self.assertEqual(L.hash_bytes(b"b6_sys")["Bytes"], "6")
        with self.assertRaises(ValueError):
            L.hash_text("x" * (L.MAX_TEXT + 1))

    def test_session_chain_verifies_and_detects_change(self):
        records = []
        L.chain_append(records, "eins", "alpha")
        L.chain_append(records, "zwei", "beta")
        self.assertTrue(L.chain_verify(records))
        self.assertNotIn("alpha", str(records))  # nur Hash, kein Text
        broken = copy.deepcopy(records)
        broken[0]["label"] = "geaendert"
        self.assertFalse(L.chain_verify(broken))
        with self.assertRaises(ValueError):
            L.chain_append(records, "  ", "x")

    def test_calm(self):
        self.assertTrue(L.calm_check("B6_SYS_CORE_ENGINE")["valid"])
        self.assertFalse(L.calm_check("b6_sys_klein")["valid"])

    def test_app_files_stay_clean(self):
        app = (ROOT / "streamlit_app.py").read_text(encoding="utf-8")
        for banned in ("innerHTML", "Aragon", "requests.", "urllib", "components.html"):
            self.assertNotIn(banned, app)
        req = (ROOT / "requirements.txt").read_text(encoding="utf-8")
        deps = [x for x in req.splitlines() if x.strip() and not x.startswith("#")]
        self.assertEqual(len(deps), 1)
        self.assertTrue(deps[0].startswith("streamlit"))


if __name__ == "__main__":
    unittest.main()
