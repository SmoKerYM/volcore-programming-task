from pathlib import Path

from volcore.generator import word_to_csv


def parse_csv_to_set(text):
    """Parse CSV to a set of (timestamp, track, height, state) tuples."""
    lines = text.strip().splitlines()[1:]  # skip header
    rows = set()
    for line in lines:
        parts = [p.strip() for p in line.split(",")]
        rows.add((parts[0], int(parts[1]), float(parts[2]), parts[3]))
    return rows


def test_reproduce_colleague_csv_through_t5():
    expected = (Path(__file__).parent / "fixtures" / "colleague_demo.csv").read_text()
    got = word_to_csv("VOLCOR", start="2026-01-01T00:00:00Z")
    assert parse_csv_to_set(got) == parse_csv_to_set(expected)


def test_full_volcore_adds_E_at_t6():
    got = word_to_csv("VOLCORE", start="2026-01-01T00:00:00Z")
    t6_events = [l for l in got.splitlines() if l.startswith("2026-01-01T00:00:06Z")]
    assert len(t6_events) > 0
