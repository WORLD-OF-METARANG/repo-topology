import ast
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile
import unittest

from scripts import analyze_snapshots, distribute_dna_wave, init_repo_list, scan_repo_batch

REPO_ROOT = Path(__file__).resolve().parents[1]
EXPECTED_ALG_AI_08_SHA256 = "e4b4d90606a11b5258b29636504ab6dc77966284dc1ee9d9ffcd5027be05e594"


def _normalize_ast_slice(source_slice: str) -> str:
    lines = [ln.strip() for ln in source_slice.splitlines()]
    return "\n".join(re.sub(r"\s+", " ", ln) for ln in lines if ln and not ln.startswith(("//", "#", "--")))


class TestSecRt02To05Remediation(unittest.TestCase):
    def test_sec_rt_04_canonical_repositories_key_and_pipeline_writes(self):
        both_keys = {"repositories": [], "repos": [{"name": "stale-legacy"}]}
        self.assertEqual(init_repo_list.read_repositories(both_keys), [])
        self.assertEqual(scan_repo_batch.read_repositories(both_keys), [])

        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "topology" / "snapshots").mkdir(parents=True)
            repos_fp = base / "topology" / "repos.json"
            state_fp = base / "topology" / "state.json"
            edges_fp = base / "topology" / "edges.json"
            repos_fp.write_text(json.dumps({"repos": [{"name": "task-hub", "role": "core"}]}), encoding="utf-8")
            state_fp.write_text(json.dumps({"analyzed_repos": [], "pending_repos": []}), encoding="utf-8")
            edges_fp.write_text(json.dumps({"edges": []}), encoding="utf-8")

            init_repo_list.main(
                repos_path=repos_fp,
                state_path=state_fp,
                fetcher=lambda: [{"name": "task-hub", "url": "https://example.test/task-hub", "isArchived": False}],
            )
            after_init = json.loads(repos_fp.read_text(encoding="utf-8"))
            self.assertIn("repositories", after_init)
            self.assertNotIn("repos", after_init)

            mock_snap = {
                "repo": "task-hub", "default_branch": "main", "description": "hub", "local_exists": False,
                "scanned_at": "2026-12-26T00:00:00Z", "file_count_sample": 1, "sample_paths": ["scripts/main.py"],
                "key_files": {"README.md": "uses ci-actions"},
                "workflows": {".github/workflows/metarang-core.yml": "WORLD-OF-METARANG/ci-actions"},
            }
            scan_repo_batch.main(argv=["1"], base_dir=base, workspace_root=base, scanner=lambda _m, _w: mock_snap)
            repos_fp.write_text(json.dumps({"repos": after_init["repositories"]}), encoding="utf-8")
            analyze_snapshots.main(argv=["task-hub"], base_dir=base)
            after_analyze = json.loads(repos_fp.read_text(encoding="utf-8"))
            self.assertIn("repositories", after_analyze)
            self.assertNotIn("repos", after_analyze)
            self.assertTrue(after_analyze["repositories"][0]["analyzed"])

    def test_sec_rt_02_dynamic_org_repos_sha256_and_alg_ai_08_fingerprint(self):
        src_text = (REPO_ROOT / "scripts" / "analyze_snapshots.py").read_text(encoding="utf-8")
        self.assertNotIn("sha1", src_text.lower())
        slice_96_143 = "\n".join(src_text.splitlines()[95:143])
        self.assertTrue(slice_96_143.startswith("def extract_edges("))
        fp = hashlib.sha256(_normalize_ast_slice(slice_96_143).encode("utf-8")).hexdigest()
        self.assertEqual(fp, EXPECTED_ALG_AI_08_SHA256)

        repos_doc = json.loads((REPO_ROOT / "topology" / "repos.json").read_text(encoding="utf-8"))
        loaded = analyze_snapshots.load_org_repos()
        self.assertEqual(loaded, {r["name"] for r in repos_doc["repositories"]})
        for req in ("audit-engine", "code-graph", "executive-specs", "shared-contracts", "shared-sdk", "multiverse-foundation"):
            self.assertIn(req, loaded)

    def test_sec_rt_03_active_fleet_dna_snapshots_and_index_schema_parity(self):
        repos_doc = json.loads((REPO_ROOT / "topology" / "repos.json").read_text(encoding="utf-8"))
        state_doc = json.loads((REPO_ROOT / "topology" / "state.json").read_text(encoding="utf-8"))
        dna_index = json.loads((REPO_ROOT / "topology" / "dna" / "index.json").read_text(encoding="utf-8"))
        active = sorted(r["name"] for r in repos_doc["repositories"])

        self.assertEqual(list(dna_index.keys()), ["schema_version", "updated_at", "total_profiles", "repos"])
        self.assertEqual(dna_index["total_profiles"], len(active))
        self.assertEqual(dna_index["repos"], active)
        self.assertEqual(sorted(state_doc["analyzed_repos"]), active)
        for slug in active:
            self.assertTrue((REPO_ROOT / "topology" / "dna" / f"{slug}.dna.json").is_file(), slug)
            self.assertTrue((REPO_ROOT / "topology" / "snapshots" / f"{slug}.json").is_file(), slug)

    def test_sec_rt_05_portable_confinement_safe_wave_dna210_and_workflow(self):
        scan_src = (REPO_ROOT / "scripts" / "scan_repo_batch.py").read_text(encoding="utf-8")
        wave_src = (REPO_ROOT / "scripts" / "distribute_dna_wave.py").read_text(encoding="utf-8")
        self.assertNotIn("D:/WORLD-OF-METARANG", scan_src)
        self.assertNotIn("task-hub#9", wave_src)
        self.assertNotIn("--force-with-lease", wave_src)

        with tempfile.TemporaryDirectory() as ws:
            (Path(ws) / ".github").mkdir()
            prev = os.environ.get("METARANG_WORKSPACE_ROOT")
            os.environ["METARANG_WORKSPACE_ROOT"] = ws
            try:
                self.assertEqual(scan_repo_batch.resolve_local_repo_dir(".github"), (Path(ws) / ".github").resolve())
                for bad in ("..", ".", "../escape", "nested/repo", "bad slug"):
                    with self.assertRaises(ValueError):
                        scan_repo_batch.resolve_local_repo_dir(bad)
            finally:
                os.environ.pop("METARANG_WORKSPACE_ROOT", None) if prev is None else os.environ.__setitem__("METARANG_WORKSPACE_ROOT", prev)

        self.assertFalse(distribute_dna_wave.build_parser().parse_args(["--workspace", "/tmp", "--repos", "task-hub"]).apply)
        with self.assertRaises(SystemExit):
            distribute_dna_wave.main(["--workspace", "/tmp", "--repos", "task-hub", "--apply"])

        gi = (REPO_ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertTrue("__pycache__/" in gi and "*.py[cod]" in gi)
        dna = json.loads((REPO_ROOT / "metarang.dna.json").read_text(encoding="utf-8"))
        repos_count = len(json.loads((REPO_ROOT / "topology" / "repos.json").read_text(encoding="utf-8"))["repositories"])
        self.assertEqual((dna["dna_schema_version"], dna["identity"]["has_agents_md"], dna["contracts"]["exposed_counts"]["abi_json"], dna["total_repositories_tracked"]), ("2.1.0", True, 0, repos_count))
        wf = (REPO_ROOT / ".github" / "workflows" / "metarang-core.yml").read_text(encoding="utf-8")
        self.assertRegex(wf, r"(?m)^permissions:\s*\{\}\s*$")
        self.assertEqual(wf.count("${{ secrets.GEMINI_API_KEY_POOL }}"), 2)
        ast.parse(scan_src)
        ast.parse(wave_src)
