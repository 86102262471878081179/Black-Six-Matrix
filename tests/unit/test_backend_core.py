import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sparten" / "01_kern"))

from backend_core import (  # noqa: E402
    HashChainLog, LRUCache, blake2b_hex, parse_registry_text,
    safe_eval_expression, sha3_256_hex, sha3_512_hex,
)


class BackendCoreTests(unittest.TestCase):
    def test_hash_lengths_and_stability(self):
        self.assertEqual(len(sha3_512_hex("b6")), 128)
        self.assertEqual(len(sha3_256_hex("b6")), 64)
        self.assertEqual(blake2b_hex("b6"), blake2b_hex("b6"))

    def test_cache_key_covers_all_parameters(self):
        base = {"prompt": "p", "depth": 3, "model": None}
        self.assertNotEqual(LRUCache.make_key(base),
                            LRUCache.make_key({**base, "model": "x"}))
        with self.assertRaises(ValueError):
            LRUCache.make_key({"bad": object()})

    def test_cache_lru_limit_and_deep_copy(self):
        cache = LRUCache(max_entries=2)
        cache.put("a", {"n": [1]}); cache.put("b", 2)
        self.assertEqual(cache.get("a"), {"n": [1]})
        cache.put("c", 3)
        self.assertIsNone(cache.get("b")); self.assertEqual(len(cache), 2)
        got = cache.get("a"); got["n"].append(9)
        self.assertEqual(cache.get("a"), {"n": [1]})

    def test_hash_chain_append_verify_and_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "log.jsonl"
            log = HashChainLog(path)
            log.append("start", {"n": 1}); log.append("next", {"n": 2})
            self.assertTrue(log.verify()); self.assertEqual(len(log.tail(1)), 1)
            self.assertEqual(HashChainLog(path).append("third", {})["seq"], 3)
            lines = path.read_text().splitlines()
            rec = json.loads(lines[0]); rec["payload"] = {"n": 99}
            lines[0] = json.dumps(rec, sort_keys=True)
            path.write_text("\n".join(lines) + "\n")
            self.assertFalse(HashChainLog(path).verify())

    def test_safe_expression(self):
        self.assertEqual(safe_eval_expression("(A+T)*G"), 9)
        self.assertEqual(safe_eval_expression("-A+10"), 9)
        for bad in ("__import__('os')", "A**2", "open(1)"):
            with self.assertRaises((ValueError, SyntaxError)):
                safe_eval_expression(bad)

    def test_registry_parser_pure(self):
        text = "[0001] Alpha | [M1] | 10[Speed] 20[Shield] <[0002]> [Self]\nkein Treffer"
        rows = parse_registry_text(text)
        self.assertEqual(len(rows), 1)
        self.assertEqual((rows[0]["id"], rows[0]["score_2"], rows[0]["next_id"]),
                         ("0001", 20, "0002"))


if __name__ == "__main__":
    unittest.main()
