import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHA = "96132def9a9e3022f7a5394f7638cdba399d1f64"
PATH = "plugins/solution-research"


def entry(catalog_path):
    catalog = json.loads((ROOT / catalog_path).read_text())
    found = [p for p in catalog["plugins"] if p["name"] == "solution-research"]
    return found[0] if len(found) == 1 else None


class SolutionResearchEntryTest(unittest.TestCase):
    def test_claude_catalog_pins_silver_bullet_plugin_path(self):
        e = entry(".claude-plugin/marketplace.json")
        self.assertIsNotNone(e, "exactly one solution-research entry")
        src = e["source"]
        # claude.ai ignores `path` on a github source and treats the repo root as the plugin.
        self.assertEqual(src["source"], "git-subdir")
        self.assertEqual(src["url"], "https://github.com/alo-exp/silver-bullet.git")
        self.assertEqual(src["path"], PATH)
        self.assertEqual(src["sha"], SHA)
        self.assertEqual(e["license"], "BUSL-1.1")

    def test_codex_catalog_pins_same_revision(self):
        e = entry(".agents/plugins/marketplace.json")
        self.assertIsNotNone(e, "exactly one solution-research entry")
        src = e["source"]
        self.assertEqual(src["source"], "url")
        self.assertEqual(src["url"], "https://github.com/alo-exp/silver-bullet.git")
        self.assertEqual(src["path"], PATH)
        self.assertEqual(src["sha"], SHA)
        self.assertEqual(e["policy"]["installation"], "AVAILABLE")


if __name__ == "__main__":
    unittest.main()
