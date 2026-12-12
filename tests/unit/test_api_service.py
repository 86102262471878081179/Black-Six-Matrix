import importlib.util, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT))
from api import service
spec=importlib.util.spec_from_file_location("bc",ROOT/"sparten/01_kern/backend_core.py")
bc=importlib.util.module_from_spec(spec); spec.loader.exec_module(bc)
class T(unittest.TestCase):
    def test_health(self): self.assertEqual(service.health()["status"],"ok")
    def test_policy(self):
        self.assertEqual(service.policy_check("publish_secrets_publicly")["outcome"],"deny")
        self.assertEqual(service.policy_check("build_document_index")["outcome"],"allow")
        self.assertEqual(service.policy_check("unbekannt")["outcome"],"review")
    def test_hash(self):
        h=service.hash_text("b6"); self.assertEqual(len(h["sha3_512"]),128); self.assertEqual(h,service.hash_text("b6"))
        with self.assertRaises(ValueError): service.hash_text("x"*(service.MAX_TEXT+1))
    def test_cors(self):
        self.assertTrue(all("127.0.0.1" in o or "localhost" in o for o in service.cors_origins("")))
        with self.assertRaises(ValueError): service.cors_origins("*")
    def test_chain(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"c.jsonl"; log=bc.HashChainLog(p); log.append("test",{"n":1})
            self.assertEqual(service.chain_verify(p),{"configured":True,"valid":True,"records":1})
            p.write_text(p.read_text().replace('"n": 1','"n": 2'))
            self.assertFalse(service.chain_verify(p)["valid"])
if __name__=="__main__": unittest.main()
