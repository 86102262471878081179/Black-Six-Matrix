import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location(
    "streamlit_architektur",
    ROOT / "sparten" / "05_oberflaeche" / "streamlit_architektur.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ArchitekturTests(unittest.TestCase):
    def test_mermaid_source_comes_from_docs(self):
        src = mod.mermaid_source()
        self.assertTrue(src.startswith("flowchart LR"))
        for sparte in ("01 Kern", "02 Dokumente", "03 Prüfung",
                       "04 Archiv", "05 Oberfläche", "06 Ausbau"):
            self.assertIn(sparte, src)

    def test_status_stays_honest(self):
        src = mod.mermaid_source()
        self.assertIn("geplant", src)
        self.assertIn("FastAPI-HTTP nur Syntax", src)
        self.assertIn("43 Tests grün", src)
        self.assertNotIn("Aragon", src)

    def test_sparten_structure(self):
        self.assertEqual(len(mod.SPARTEN), 6)
        self.assertIn("geplant", mod.SPARTEN[-1][0])


if __name__ == "__main__":
    unittest.main()
