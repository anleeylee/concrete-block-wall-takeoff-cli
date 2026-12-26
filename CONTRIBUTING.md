# Contributing to Concrete Block Wall Takeoff CLI

Contributions should improve deterministic estimating, input validation, documentation or reproducible open data.

## Development

1. Use Python 3.10 or newer and no third-party runtime dependency.
2. Set `PYTHONPATH=src` and run `python -m unittest discover -s tests -v`.
3. Run the example CLI and `python scripts/reproduce_data.py` after changing calculation code.
4. Add tests for changed behavior and update the data dictionary when a published field changes.
5. Never silently invent dimensions, ratings, prices or code requirements. Identify synthetic scenarios and user-supplied assumptions.

## External links

Links to ConcreteSketch must remain relevant to the tool or dataset methodology. Do not add unrelated promotional links, doorway pages or claims of guaranteed search ranking.

By contributing, you agree that code is MIT licensed and data is CC BY 4.0 licensed.
