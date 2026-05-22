# Volcore Programming Task — Mingwei Yan

A small Python tool that converts a word into a CSV controlling an art
installation's lights. Reproduces the provided demo (`VOLCORE` across t=0..6,
one letter per second) and supports arbitrary words built from the defined
letter library.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate         # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python -m volcore VOLCORE -o examples/volcore.csv
python -m volcore HELLO --start 2026-06-01T12:00:00Z
python -m volcore CAT                              # writes to stdout
```

Supported letters: **V, O, L, C, R, E, A, B, T, H, S**. Add more by appending
to `LETTERS` in [volcore/letters.py](volcore/letters.py) — each entry is a 3×5
grid of `0`/`1`, top-to-bottom.

## Physical model

- 3 vertical tracks spaced 0.5m apart
- 5 lights per track at heights `0.75, 1.25, 1.75, 2.25, 2.75`m
- Lights persist in their state until told to change
- A light is never instructed to enter the state it is already in (enforced by
  the diff in [volcore/generator.py](volcore/generator.py))

The CSV format is `timestamp, track_number, height_above_ground_meters, state`
— one row per state change.

## How the demo continues (t=6 = E)

To decode the colleague's CSV, I first drew the 15 light positions on paper
and used a highlighter to mark the on-lights at each timestamp, frame by
frame. That made the letters jump out — V-O-L-C-O-R, one per second:

![Hand-drawn decoding of t=0..5](Light_Puzzle_Hand_Draw.png)

The next letter is **E**, completing the company name "VOLCORE". Each letter
is designed as a 3×5 grid where adjacent lit lights auto-connect via glowing
strips (within 0.75m), so a minimal set of lit pixels renders as a readable
letter.

See the full output at [examples/volcore.csv](examples/volcore.csv).

## Tests

```bash
pytest -v
```

Covers:
- Grid primitives and position mapping ([tests/test_grid.py](tests/test_grid.py))
- Letter library validity + exact match against the colleague's CSV
  ([tests/test_letters.py](tests/test_letters.py))
- Diff correctness, including the no-no-op rule
  ([tests/test_generator.py](tests/test_generator.py))
- Golden test reproducing the colleague's demo end-to-end
  ([tests/test_golden.py](tests/test_golden.py) against
  [tests/fixtures/colleague_demo.csv](tests/fixtures/colleague_demo.csv))
