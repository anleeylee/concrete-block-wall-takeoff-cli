# Concrete Block Wall Takeoff CLI

> Offline companion for the [ConcreteSketch concrete block and mortar calculator](https://concretesketch.com/concrete-block-calculator). Project portal: [ConcreteSketch — sketch the pour, get the order](https://concretesketch.com/).

**Multi-wall CMU takeoff with rectangular openings, custom block faces, bond beams, mortar bags and core-fill grout.**

**Keywords:** concrete block calculator, CMU wall takeoff, mortar bag estimator, core fill grout, bond beam blocks, Python CLI

## Why this PC companion exists

ConcreteSketch calculates one block wall with openings, mortar and grout. This PC companion consolidates many walls and projects, supports custom nominal faces with explicit ratings, identifies bond-beam unit quantities and rounds shared mortar procurement at the project boundary.

## Features

- Multiple walls and rectangular door/window openings per project
- Custom nominal face dimensions with required user-supplied grout and mortar ratings
- Block waste, bond-beam courses, filled ratio, grout and 60/80 lb mortar bags
- Project-level procurement rounding, CSV/JSON output and 36 reproducible wall references

![Concrete Block Wall Takeoff CLI offline workflow](docs/overview.svg)

## Quick start

Requires Python 3.10+. No third-party runtime packages, account, API key or network connection is needed.

```bash
git clone https://github.com/anleeylee/concrete-block-wall-takeoff-cli.git
cd concrete-block-wall-takeoff-cli
$env:PYTHONPATH = "src"  # Windows PowerShell
python -m concrete_block_wall_takeoff.cli --input examples/walls.csv --output block-takeoff.csv --format csv
python -m unittest discover -s tests -v
```

On macOS/Linux, use `export PYTHONPATH=src` instead of the PowerShell environment assignment. You can also run `pip install -e .` and use the installed `concrete-block-wall-takeoff-cli` command.

## Input contract

CSV columns:

```text
project_id, wall_id, length_ft, height_ft, face_length_in, face_height_in, waste_pct, filled_ratio, grout_yd3_per_block, mortar_blocks_per_80lb_bag, mortar_blocks_per_60lb_bag, bond_beam_courses, openings_ft
```

`openings_ft` uses semicolon-separated `width,height` pairs in feet. The standard 16 × 8 in nominal face has documented default ratings. Custom faces require explicit grout and mortar coverage values.

Numeric fields use the units in their names. The example file demonstrates the complete schema. Invalid, negative or inconsistent quantities fail loudly rather than receiving invented defaults.

## Outputs and calculation boundaries

- Intermediate calculations remain unrounded until a documented purchase or reporting boundary.
- Reference constants are separated from user-supplied geometry, material ratings and estimating assumptions.
- Outputs are deterministic and suitable for reproducible estimating, testing and data analysis.

## Companion open dataset

The repository includes the same files published as **[Concrete Block Wall Takeoff Reference](https://www.kaggle.com/datasets/leeanleey/concrete-block-wall-reference)** on Kaggle:

- `data/block_wall_takeoff_reference.csv`
- `data/block_parameter_registry.csv`
- `data/data_dictionary.csv`

`data/data_dictionary.csv` defines every published column. `scripts/reproduce_data.py` regenerates the derived tables with the package code. Data is CC BY 4.0; code is MIT.

## Dataset methodology

The 36-row derived table covers three wall lengths, three heights and four core-fill ratios using a nominal 16 × 8 in face, 5% waste and one bond-beam course. A five-row parameter registry keeps block coverage, waste, grout and mortar rates linked to their source and scope.

## Methodology and sources

- [ConcreteSketch methodology and parameter data dictionary](https://concretesketch.com/about) — calculation assumptions, rounding boundaries and provenance tiers.
- [ConcreteSketch concrete block and mortar calculator](https://concretesketch.com/concrete-block-calculator) — interactive browser version and worked examples.
- [CEMEX USA block calculator](https://www.cemexusa.com/blocks-calculator) — blocks-per-area convention and waste context.

## Limitations

Material estimating only. Rectangular openings are subtracted independently without overlap detection. Bond-beam units are identified within the total block count, not added twice. The tool does not design reinforcement, lintels, bearing, structural masonry or code compliance. Custom block widths and products require measured core volume and manufacturer mortar coverage.

## Repository structure

```text
concrete-block-wall-takeoff-cli/
├── README.md
├── index.html
├── sitemap.xml
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
├── docs/overview.svg
├── examples/walls.csv
├── src/concrete_block_wall_takeoff/
│   ├── __init__.py
│   ├── __main__.py
│   ├── core.py
│   └── cli.py
├── tests/test_core.py
├── scripts/reproduce_data.py
└── data/
    ├── LICENSE
    ├── README.md
    ├── datapackage.json
    ├── block_wall_takeoff_reference.csv
    ├── block_parameter_registry.csv
```

## Citation

```text
ConcreteSketch contributors (2026). Concrete Block Wall Takeoff CLI (Version 1.0.0) [Computer software].
https://github.com/anleeylee/concrete-block-wall-takeoff-cli
Companion data: https://www.kaggle.com/datasets/leeanleey/concrete-block-wall-reference
```

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md). Code is released under the [MIT License](LICENSE); datasets under [CC BY 4.0](data/LICENSE).
