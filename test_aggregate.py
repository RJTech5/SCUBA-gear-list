import json
import tempfile
import unittest
from pathlib import Path

from aggregate import aggregate


class AggregateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.brands = self.root / "brands"
        self.brands.mkdir()

    def product(self, name):
        return {
            "name": name,
            "product_serial": "",
            "product_type": "Mask",
            "description": "A mask",
            "brand": "Example",
            "manufacturer": "Example",
            "additional": "",
        }

    def write_json(self, path, value):
        path.write_text(json.dumps(value), encoding="utf-8")

    def test_builds_stable_brand_and_root_catalogs(self):
        first = self.brands / "A"
        second = self.brands / "B"
        first.mkdir()
        second.mkdir()
        self.write_json(first / "masks.json", [self.product("Mask")])
        self.write_json(first / "fins.json", [self.product("Fins")])
        self.write_json(second / "masks.json", [self.product("Other")])

        aggregate(self.root)
        initial = (self.root / "products.json").read_text(encoding="utf-8")
        aggregate(self.root)

        self.assertEqual(initial, (self.root / "products.json").read_text(encoding="utf-8"))
        self.assertEqual(
            [p["name"] for p in json.loads(initial)], ["Fins", "Mask", "Other"]
        )
        self.assertEqual(
            len(json.loads((first / "products.json").read_text(encoding="utf-8"))), 2
        )
        self.assertEqual(
            len(json.loads((second / "products.json").read_text(encoding="utf-8"))), 1
        )

    def test_invalid_input_does_not_replace_catalogs(self):
        brand = self.brands / "A"
        brand.mkdir()
        self.write_json(brand / "masks.json", [{"name": "Incomplete"}])
        (self.root / "products.json").write_text("unchanged", encoding="utf-8")

        with self.assertRaisesRegex(ValueError, "invalid product"):
            aggregate(self.root)

        self.assertEqual(
            (self.root / "products.json").read_text(encoding="utf-8"), "unchanged"
        )
        self.assertFalse((brand / "products.json").exists())

    def test_category_must_be_an_array(self):
        brand = self.brands / "A"
        brand.mkdir()
        self.write_json(brand / "masks.json", self.product("Mask"))

        with self.assertRaisesRegex(ValueError, "expected an array"):
            aggregate(self.root)


if __name__ == "__main__":
    unittest.main()
