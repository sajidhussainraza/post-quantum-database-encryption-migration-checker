import json, subprocess, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import post_quantum_database_encryption_migration_checker as tool

ROOT=Path(__file__).resolve().parents[1]
def load(name): return json.loads((ROOT/f"examples/sample-{name}.json").read_text())
class AuditTests(unittest.TestCase):
    def test_hardened_scores_100(self):
        r=tool.audit(load("hardened")); self.assertEqual(r["score"],100.0); self.assertEqual(r["grade"],"A"); self.assertEqual(r["findings"],[])
    def test_critical_scores_zero(self):
        r=tool.audit(load("critical")); self.assertEqual(r["score"],0.0); self.assertEqual(r["verdict"],"CRITICAL")
    def test_exposed_between(self):
        r=tool.audit(load("exposed")); self.assertTrue(0<r["score"]<100)
    def test_item_count(self): self.assertEqual(tool.audit(load("hardened"))["item_count"],3)
    def test_findings_sorted_critical_first(self):
        r=tool.audit(load("critical")); self.assertEqual(r["findings"][0]["severity"],"critical")
    def test_every_finding_has_fix(self):
        for f in tool.audit(load("critical"))["findings"]: self.assertTrue(f["fix"] and f["detail"])
    def test_grade_boundaries(self):
        self.assertEqual([tool.grade_for(x) for x in (90,75,60,40,39)],["A","B","C","D","F"])
    def test_rejects_non_object(self):
        with self.assertRaises(ValueError): tool.audit([])
    def test_rejects_empty_items(self):
        with self.assertRaises(ValueError): tool.audit({"organization":"X","database_estates":[]})
    def test_rejects_duplicate_ids(self):
        d=load("hardened"); d["database_estates"][1]["id"]=d["database_estates"][0]["id"]
        with self.assertRaises(ValueError): tool.audit(d)
    def test_rejects_bad_criticality(self):
        d=load("hardened"); d["database_estates"][0]["criticality"]="urgent"
        with self.assertRaises(ValueError): tool.audit(d)
    def test_rejects_non_bool_check(self):
        d=load("hardened"); d["database_estates"][0]["db_crypto_inventoried"]="yes"
        with self.assertRaises(ValueError): tool.audit(d)
    def test_missing_check_counts_as_gap(self):
        d=load("hardened"); del d["database_estates"][0]["db_crypto_inventoried"]
        self.assertTrue(any(f["id"]=="db_crypto_inventoried" for f in tool.audit(d)["findings"]))
    def test_render_text(self): self.assertIn("Score:",tool.render(tool.audit(load("exposed")),"text"))
    def test_render_json(self): self.assertEqual(json.loads(tool.render(tool.audit(load("hardened")),"json"))["score"],100.0)
    def test_render_csv_header(self): self.assertTrue(tool.render(tool.audit(load("critical")),"csv").startswith("severity,subject"))
    def test_cli_hardened_passes_gate(self):
        self.assertEqual(tool.main([str(ROOT/"examples/sample-hardened.json"),"--fail-below","90"]),0)
    def test_cli_critical_fails_gate(self):
        self.assertEqual(tool.main([str(ROOT/"examples/sample-critical.json"),"--fail-below","50"]),1)
    def test_cli_missing_file(self): self.assertEqual(tool.main(["/nonexistent.json"]),2)
    def test_cli_bad_fail_below(self):
        self.assertEqual(tool.main([str(ROOT/"examples/sample-hardened.json"),"--fail-below","101"]),2)
    def test_subprocess_json_format(self):
        out=subprocess.run([sys.executable,str(ROOT/"post_quantum_database_encryption_migration_checker.py"),str(ROOT/"examples/sample-hardened.json"),"--format","json"],capture_output=True,text=True)
        self.assertEqual(out.returncode,0); self.assertEqual(json.loads(out.stdout)["tool"],"post-quantum-database-encryption-migration-checker")
    def test_weights_sum_100(self): self.assertEqual(sum(c[2] for c in tool.CHECKS),100)
if __name__=="__main__": unittest.main()
