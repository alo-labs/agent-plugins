"""Check the two marketplace entries stay pinned to the approved release."""
import json
import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME = "whatsapp-read"
REPO = "alo-exp/whatsapp-agent"
VERSION = "0.1.0"
SHA = "446e7a5552b26d840eef7450c241aa1824665196"


class WhatsAppReadEntry(unittest.TestCase):
    def test_plugin_listings(self):
        paths = {
            ".agents/plugins/marketplace.json": {
                "source": "url", "url": f"https://github.com/{REPO}.git"
            },
            ".claude-plugin/marketplace.json": {
                "source": "github", "repo": REPO
            },
        }
        for path, source in paths.items():
            with self.subTest(path=path):
                catalog = json.loads((ROOT / path).read_text(encoding="utf-8"))
                entries = [x for x in catalog["plugins"] if x["name"] == NAME]
                self.assertEqual(len(entries), 1)
                entry = entries[0]
                self.assertEqual(entry["version"], VERSION)
                self.assertEqual(entry["license"], "MIT")
                self.assertIn("read-only", entry["description"].lower())
                self.assertEqual(entry["source"], {**source, "ref": f"v{VERSION}", "sha": SHA})
        cursor = json.loads((ROOT / ".cursor-plugin/marketplace.json").read_text(encoding="utf-8"))
        self.assertNotIn(NAME, [x["name"] for x in cursor["plugins"]])
