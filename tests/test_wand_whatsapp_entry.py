import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
LOCI = (".agents/plugins/marketplace.json", ".claude-plugin/marketplace.json")
HEAD = "901a2a8140da068fe6890d954dee74289940ee79"


class WandWhatsAppEntry(unittest.TestCase):
    def test_new_name_and_legacy_listing(self):
        for filename in LOCI:
            with self.subTest(filename=filename):
                plugins = json.loads((ROOT / filename).read_text(encoding="utf-8"))["plugins"]
                wand = [p for p in plugins if p["name"] == "wand-whatsapp-agent"]
                self.assertEqual(len(wand), 1)
                self.assertEqual((wand[0]["version"], wand[0]["license"]), ("0.2.0", "MIT"))
                self.assertEqual((wand[0]["source"]["ref"], wand[0]["source"]["sha"]), ("v0.2.0", HEAD))
                legacy = [p for p in plugins if p["name"] == "whatsapp-read"]
                self.assertEqual([p["version"] for p in legacy], ["0.1.0"])
