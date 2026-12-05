import json
import tempfile
import unittest
from pathlib import Path

from catalog import Catalog, Part, SEED


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = Catalog.load(SEED)

    def test_structure(self):
        self.assertEqual(list(self.catalog.platforms), ["Laptops", "Desktops"])
        self.assertEqual(self.catalog.root.height(), 3)
        self.assertEqual(len(self.catalog.search("")), 132)
        for n in self.catalog.search(""):
            self.assertEqual(n.depth(), 3)
            self.assertEqual(n.parent.name, n.data.category)

    def test_model(self):
        self.assertEqual(self.catalog.search("358H")[0].data.specs["Threads"], "16")
        self.assertEqual(self.catalog.search("unknown part"), [])

    def test_platform_matches(self):
        for term in ("RTX 4060", "Samsung 990 PRO 1TB"):
            self.assertEqual({n.data.platform for n in self.catalog.search(term)}, {"Laptops", "Desktops"})

    def test_insert_delete(self):
        part = Part("Desktops", "Demo", "Demo part", {"Size":"1 mm"})
        n = self.catalog.insert(part)
        self.assertIs(self.catalog.root.find("Demo part"), n)
        with self.assertRaises(ValueError):
            self.catalog.insert(part)
        self.catalog.delete(n)
        self.assertIsNone(self.catalog.root.find("Demo part"))

    def test_expansion(self):
        for query, count in (("i9", 8), ("Ryzen", 14), ("RTX 5000 series", 13)):
            results = self.catalog.search(query)
            self.assertEqual(len(results), count)
            self.assertEqual({n.data.platform for n in results}, {"Laptops", "Desktops"})
        self.assertEqual(len(self.catalog.search("rizeon")), 14)
        self.assertEqual(len(self.catalog.search("RTX 5060 laptop")), 1)

    def test_upgrade(self):
        records = json.loads(SEED.read_text(encoding="utf-8"))
        removed = records.pop()
        records.append(dict(removed, name="Custom model"))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "my_parts.json"
            path.write_text(json.dumps(records), encoding="utf-8")
            upgraded = Catalog.load(path)
            self.assertTrue(upgraded.search("Custom model"))
            self.assertFalse(any(n.data.platform == removed["platform"]
                                 for n in upgraded.search(removed["name"])))
            upgraded.delete(upgraded.search("14900HX")[0])
            upgraded.save(path)
            reopened = Catalog.load(path)
            self.assertFalse(reopened.search("14900HX"))
            self.assertEqual(len(reopened.search("RTX 50 series")), 13)

    def test_persistence(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "parts.json"
            self.catalog.delete(self.catalog.search("358H")[0])
            self.catalog.save(path)
            self.assertEqual(Catalog.load(path).search("358H"), [])
            self.assertEqual(len(Catalog.load(SEED).search("358H")), 1)


if __name__ == "__main__":
    unittest.main()
