import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LOCI = (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json")
HEAD = "ae2fd49de2ff2f48b3e10fbb493c0ba38cc819f6"


class WandWhatsAppEntry(unittest.TestCase):
    def test_wand_replaces_legacy_listing(self):
        for filename in LOCI:
            with self.subTest(filename=filename):
                plugins = json.loads((ROOT / filename).read_text(encoding="utf-8"))["plugins"]
                wand = [p for p in plugins if p["name"] == "wand-whatsapp-agent"]
                self.assertEqual(len(wand), 1)
                self.assertEqual((wand[0]["version"], wand[0]["license"]), ("0.3.0", "MIT"))
                self.assertEqual((wand[0]["source"]["ref"], wand[0]["source"]["sha"]), ("v0.3.0", HEAD))
                self.assertNotIn("No sending", wand[0]["description"])
                self.assertIn("owner-signed", wand[0]["description"])
                legacy = [p for p in plugins if p["name"] == "whatsapp-read"]
                self.assertEqual(legacy, [])
