# SCUBA gear list

A starting catalog of scuba equipment from several brands. It is not exhaustive;
availability and specifications can change. Consult the manufacturer before
choosing or using equipment.

## Structure

```text
brands/
  Aqua Lung/
    regulators.json       # source data, one JSON array per category
    bcds.json
    exposure-protection.json
    masks.json
    fins.json
    snorkels.json
    products.json         # generated brand aggregate
  ...
products.json             # generated aggregate of all brands
aggregate.py
```

Additional category files, such as dive computers and rebreathers, are included
where products are listed. Each product has these string fields:

- `name`: model name.
- `product_serial`: serial number, or an empty string when unknown. These are
  product models, not individual serialized items.
- `product_type`: equipment category.
- `description`: short description.
- `brand` and `manufacturer`: brand and manufacturer names.
- `additional`: source URL for the product or manufacturer catalog.

Product names and manufacturer links were researched using the
[Submersion equipment catalogue](https://github.com/submersion-app/equipment-catalogue),
which records manufacturer sources. The manufacturer pages were not directly
accessible during this catalog's creation; links and details should be checked
before relying on them. Some links point to a particular variant or catalog page.

## Updating aggregates

Edit or add JSON arrays in `brands/<brand>/`, with every product containing
exactly the fields above. Then run, from any working directory:

```sh
python3 /path/to/SCUBA-gear-list/aggregate.py
```

The script reads each immediate brand folder's `*.json` files except
`products.json`, validates the field names and string values, and overwrites
the generated brand and root `products.json` files. Files and folders are read
in sorted order; products retain their order within each source file. Do not
edit generated files directly. The script does not deduplicate products.

Run the standard-library tests from the repository root with
`python3 -m unittest -v`.
