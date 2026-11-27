# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Advent of Code 2025 solutions in Python 3.13. This is a learning/puzzle-solving repo, not a production application.

## Environment Setup

- Python 3.13.9 (managed via `.python-version`)
- Package manager: Poetry (uses `pyproject.toml` and `poetry.lock`)
- Virtual environment: `.venv/` in project root
- Formatter: `black` with line-length 102 and skip-string-normalization

## Running Solutions

Each day's solution is a standalone script that uses assertions to verify answers:
```
python -m app.day01
```
Solutions import from `app/advent.py` using relative imports (e.g., `from advent import parse, ints`), so they can also be run directly:
```
cd app && python day01.py
```

## Running Tests

```
pytest                      # run all tests
pytest tests/test_advent.py # test the shared utility library
pytest -k test_binary_search # run a single test
```

## Code Structure

- **`app/advent.py`** — Shared utility library imported by all solutions. Contains:
  - `parse(day, parser, sep, root)` — Primary input parsing function; reads `app/dayNN.txt` and splits/transforms input
  - `ints()`, `atoms()`, `digits()`, `positive_ints()` — Text-to-number extraction (Norvig-style)
  - `grid_to_dict()`, `grid_neighbors()`, `grid_word_search()` — Grid utilities using complex numbers for coordinates (real=col, imag=row)
  - General utilities: `binary_search`, `compose`, `iterate`, `partition`, `quantify`, `mapt`
- **`app/dayNN.py`** — Solution for day N. May have alternate approaches as `dayNN_alt.py`, `dayNN_concise.py`, etc.
- **`app/dayNN.txt`** — Puzzle input files (gitignored)
- **`tests/`** — Pytest tests, primarily for `advent.py` utilities

## Conventions

- Grid coordinates use Python complex numbers: `complex(col, row)` where real=x/col, imag=y/row
- Solutions verify correctness via `assert` statements at the bottom of each file
- The `parse()` function's `root` parameter defaults to `'app'` but tests use `root='tests'` with sample data
- Available libraries: numpy, pandas, networkx, matplotlib, scipy, shapely, portion, attrs
