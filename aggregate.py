#!/usr/bin/env python3
"""Build the brand and repository product catalogs from category files."""

import json
from pathlib import Path


FIELDS = {
    "name",
    "product_serial",
    "product_type",
    "description",
    "brand",
    "manufacturer",
    "additional",
}
AGGREGATE_NAME = "products.json"


def aggregate(root):
    root = Path(root)
    catalogs = []

    for brand_dir in sorted((root / "brands").iterdir()):
        if not brand_dir.is_dir():
            continue
        products = []
        for path in sorted(brand_dir.glob("*.json")):
            if path.name == AGGREGATE_NAME:
                continue
            with path.open(encoding="utf-8") as source:
                entries = json.load(source)
            if not isinstance(entries, list):
                raise ValueError(f"{path}: expected an array of products")
            for entry in entries:
                if (
                    not isinstance(entry, dict)
                    or set(entry) != FIELDS
                    or not all(isinstance(value, str) for value in entry.values())
                ):
                    raise ValueError(f"{path}: invalid product: {entry!r}")
            products.extend(entries)
        catalogs.append((brand_dir / AGGREGATE_NAME, products))

    all_products = [product for _, products in catalogs for product in products]
    catalogs.append((root / AGGREGATE_NAME, all_products))
    for path, products in catalogs:
        with path.open("w", encoding="utf-8") as output:
            json.dump(products, output, ensure_ascii=False, indent=2)
            output.write("\n")


if __name__ == "__main__":
    aggregate(Path(__file__).resolve().parent)
