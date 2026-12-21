import pathlib
import unittest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class TestBootloaderTemplates(unittest.TestCase):
    def test_canonical_bootloader_templates_and_guides(self):
        targets = [
            REPO_ROOT / "topology" / "agents-guides" / "TEMPLATE.GEMINI.md",
            REPO_ROOT / "topology" / "agents-guides" / "TEMPLATE.AGENTS.md",
            REPO_ROOT / "GEMINI.md",
            REPO_ROOT / "AGENTS.md",
        ]
        for fp in targets:
            self.assertTrue(fp.is_file(), f"Missing {fp}")
            raw = fp.read_bytes()
            self.assertNotIn(b"\r\n", raw, f"CRLF forbidden in {fp}")
            text = raw.decode("utf-8")
            self.assertIn("Autonomous Preflight Bootloader", text)
            self.assertIn("metarang_preflight.py", text)
            self.assertIn("metarang_get_live_governance_context", text)


if __name__ == "__main__":
    unittest.main()
