# Concrete Block Wall Takeoff Reference

> Citation-ready open data companion to the [ConcreteSketch concrete block and mortar calculator](https://concretesketch.com/concrete-block-calculator). Maintained with links to [ConcreteSketch](https://concretesketch.com/).

## Overview

The 36-row derived table covers three wall lengths, three heights and four core-fill ratios using a nominal 16 × 8 in face, 5% waste and one bond-beam course. A five-row parameter registry keeps block coverage, waste, grout and mortar rates linked to their source and scope.

## Files

- `block_wall_takeoff_reference.csv` — 36 data rows.
- `block_parameter_registry.csv` — 5 data rows.
- `data_dictionary.csv` — field names, inferred data types and definitions for every file.
- `datapackage.json` — machine-readable resource manifest.
- `dataset-metadata.json` — Kaggle publication metadata.

## Data provenance and scope

- **Source-listed rows** retain publisher, URL, verification status and applicability notes.
- **Derived rows** are deterministic calculations from documented formulas, not field measurements.
- **Synthetic scenarios** test algorithms under explicit inputs; they are not presented as supplier ratings or universal construction policies.
- Empty or unknown values are not imputed. Check `record_type`, `verification_status`, `scope` and source URLs before reuse.

## Sources and methodology

- [ConcreteSketch methodology](https://concretesketch.com/about)
- [ConcreteSketch concrete block and mortar calculator](https://concretesketch.com/concrete-block-calculator)
- [CEMEX USA block calculator](https://www.cemexusa.com/blocks-calculator) — blocks-per-area convention and waste context.

## Reuse and citation

CSV files use UTF-8 encoding and comma delimiters. Numeric values retain enough precision to reproduce the published results; display rounding alone does not define purchase rounding.

```text
ConcreteSketch contributors (2026). Concrete Block Wall Takeoff Reference (Version 1.0.0) [Data set].
https://www.kaggle.com/datasets/leeanleey/concrete-block-wall-reference
Project portal: https://concretesketch.com/
```

License: **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Attribute ConcreteSketch, link to the license and indicate changes. Code that regenerates derived tables is available in the matching GitHub repository and is MIT licensed.

## Version

- 1.0.0 — initial public release, 2026-12-26.
