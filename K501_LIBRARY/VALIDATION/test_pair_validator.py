import json, tempfile, unittest
from pathlib import Path
from validate_pairs import validate_pair, discover

class PairValidatorTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        (self.root/"K501_LIBRARY").mkdir()
        (self.root/"RIGHTS_REGISTER.json").write_text(json.dumps({"grants":[]}),encoding="utf-8")
        self.md=self.root/"K501_LIBRARY"/"fixture.md"
        self.js=self.root/"K501_LIBRARY"/"fixture.json"
        self.obj={"schema":"K501_FIXTURE/1.0","artifact_id":"FIX-001","version":"1.0.0",
                  "status":["CANDIDATE","OPEN"],"operator_time_anchor":1798800000,
                  "origin":{"name":"Patrick Robert Miller (Iinkognit0)"},
                  "license":"CC-BY-4.0","semantic_marker":"SEMANTIC_MARKER"}
        self.md_text=("# Fixture\nArtifact ID: `FIX-001` · Version: `1.0.0` · "
                      "State: `CANDIDATE/OPEN`\nTime anchor: `1798800000`\n"
                      "Patrick Robert Miller (Iinkognit0)\nCC BY 4.0\nSEMANTIC_MARKER")
        self.md.write_text(self.md_text,encoding="utf-8")
        self.js.write_text(json.dumps(self.obj),encoding="utf-8")
        self.rights={"K501_LIBRARY/fixture.md":{"license":"CC-BY-4.0","grantor":"Patrick Robert Miller (Iinkognit0)"},
                     "K501_LIBRARY/fixture.json":{"license":"CC-BY-4.0","grantor":"Patrick Robert Miller (Iinkognit0)"}}
    def tearDown(self): self.tmp.cleanup()
    def run_pair(self,markers=None): return validate_pair(self.md,self.js,self.root,self.rights,markers)
    def test_positive_pair(self): self.assertEqual(self.run_pair()["structural_gate"],"PASS")
    def test_missing_counterpart(self):
        self.js.unlink()
        _,gaps=discover(self.root)
        self.assertIn("MISSING_JSON:"+self.md.as_posix(),gaps)
    def test_identity_mismatch(self):
        self.obj["artifact_id"]="OTHER"; self.js.write_text(json.dumps(self.obj))
        self.assertIn("PAIR_IDENTITY_MISMATCH",self.run_pair()["errors"])
    def test_status_mismatch(self):
        self.obj["status"]=["RELEASED"]; self.js.write_text(json.dumps(self.obj))
        self.assertIn("PAIR_STATUS_MISMATCH",self.run_pair()["errors"])
    def test_time_mismatch(self):
        self.obj["operator_time_anchor"]=1798800001; self.js.write_text(json.dumps(self.obj))
        self.assertIn("PAIR_TIME_MISMATCH",self.run_pair()["errors"])
    def test_rights_provenance_mismatch(self):
        self.rights["K501_LIBRARY/fixture.md"]["grantor"]="Other"
        self.assertIn("RIGHTS_GRANTOR_MISMATCH:K501_LIBRARY/fixture.md",self.run_pair()["errors"])
    def test_dangling_reference(self):
        self.md.write_text(self.md_text+" K501_LIBRARY/MISSING.md")
        self.assertIn("DANGLING_REFERENCE:K501_LIBRARY/MISSING.md",self.run_pair()["errors"])
    def test_license_declaration_gap_is_warning(self):
        self.md.write_text(self.md_text.replace("CC BY 4.0",""))
        result=self.run_pair()
        self.assertIn("PAIR_LICENSE_NOT_DECLARED_IN_MD",result["warnings"])
        self.assertEqual(result["metadata_gate"],"OPEN")
        self.assertEqual(result["structural_gate"],"PASS")
    def test_license_declaration_gap_in_json_is_warning(self):
        self.obj.pop("license")
        self.js.write_text(json.dumps(self.obj),encoding="utf-8")
        result=self.run_pair()
        self.assertIn("PAIR_LICENSE_NOT_DECLARED_IN_JSON",result["warnings"])
        self.assertEqual(result["metadata_gate"],"OPEN")
        self.assertEqual(result["structural_gate"],"PASS")
    def test_rights_license_mismatch(self):
        self.rights["K501_LIBRARY/fixture.md"]["license"]="MIT"
        self.assertIn("RIGHTS_LICENSE_MISMATCH:K501_LIBRARY/fixture.md",self.run_pair()["errors"])
    def test_semantic_marker_mismatch(self):
        self.md.write_text(self.md_text.replace("SEMANTIC_MARKER",""))
        result=self.run_pair(["SEMANTIC_MARKER"])
        self.assertEqual(result["semantic_gate"],"FAIL")
    def test_semantic_marker_parity(self):
        self.assertEqual(self.run_pair(["SEMANTIC_MARKER"])["semantic_gate"],"MARKER_PARITY_PASS")

if __name__=="__main__": unittest.main()
