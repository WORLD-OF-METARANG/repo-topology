import json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class TestRepoTopologyAuditBaseline(unittest.TestCase):
    def test_dna_manifest_edges_schema_and_readme_microdata(self):
        dna = json.loads((ROOT / "metarang.dna.json").read_text(encoding="utf-8"))
        self.assertIn("dna_schema_version", dna)
        self.assertIn("identity", dna)
        self.assertTrue((ROOT / "schemas/edges.schema.json").is_file())
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertGreater(len(readme), 400)
        self.assertIn("https://schema.org/SoftwareSourceCode", readme)
if __name__ == "__main__":
    unittest.main()
