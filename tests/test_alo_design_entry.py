import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "alo-design"
SOURCE = {
    "source": "github",
    "repo": "alo-exp/design",
    "ref": "main",
    "sha": "69ba5945e0f24dafce475858edc77e3c27f6a6db",
}
FORBIDDEN = ("silver bullet", "silver-bullet", "exo-kernel")


def load(catalog_path):
    return json.loads((ROOT / catalog_path).read_text(encoding="utf-8"))


def entries(catalog_path):
    return [p for p in load(catalog_path)["plugins"] if p.get("name") == NAME]


class AloDesignEntryTest(unittest.TestCase):
    def setUp(self):
        found = entries(".claude-plugin/marketplace.json")
        self.assertEqual(len(found), 1, "exactly one alo-design entry")
        self.entry = found[0]

    def test_source_pins_design_repo_revision(self):
        self.assertEqual(self.entry["source"], SOURCE)

    def test_release_metadata(self):
        e = self.entry
        self.assertEqual(e["version"], "0.3.0")
        self.assertEqual(e["license"], "MIT")
        self.assertEqual(e["category"], "design")
        self.assertIs(e["strict"], True)
        self.assertEqual(e["homepage"], "https://github.com/alo-exp/design")
        self.assertEqual(e["repository"], "https://github.com/alo-exp/design")
        self.assertEqual(e["author"]["name"], "Ālo Labs")
        self.assertEqual(e["author"]["url"], "https://alolabs.dev")

    def test_description_mentions_design_md(self):
        description = self.entry["description"]
        self.assertIsInstance(description, str)
        self.assertTrue(description.strip())
        self.assertIn("DESIGN.md", description)

    def test_entry_avoids_forbidden_terms(self):
        blob = json.dumps(self.entry, ensure_ascii=False).lower()
        for term in FORBIDDEN:
            with self.subTest(term=term):
                self.assertNotIn(term, blob)
                self.assertNotIn(term, self.entry["description"].lower())

    def test_absent_from_codex_catalog(self):
        self.assertEqual(entries(".agents/plugins/marketplace.json"), [])


if __name__ == "__main__":
    unittest.main()
