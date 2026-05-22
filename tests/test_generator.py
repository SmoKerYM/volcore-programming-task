import pytest
from volcore.generator import compute_diff, word_to_csv
from volcore.grid import ALL_OFF, grid_to_state
from volcore.letters import LETTERS


def test_diff_identical_states_empty():
    state = grid_to_state(LETTERS["V"])
    assert compute_diff(state, state) == []


def test_diff_off_to_V_has_9_events():
    diff = compute_diff(ALL_OFF, grid_to_state(LETTERS["V"]))
    assert len(diff) == 9
    assert all(e[2] == "on" for e in diff)


def test_diff_V_to_O_matches_colleague_t1():
    diff = set(compute_diff(grid_to_state(LETTERS["V"]), grid_to_state(LETTERS["O"])))
    assert diff == {(1, 0.75, "on"), (2, 2.75, "on"), (3, 0.75, "on")}


def test_diff_never_emits_no_op():
    before = {(1, 2.75): "on", (1, 2.25): "off"}
    after = {(1, 2.75): "on", (1, 2.25): "on"}
    diff = compute_diff(before, after)
    assert diff == [(1, 2.25, "on")]


def test_word_to_csv_header():
    csv = word_to_csv("V", start="2026-01-01T00:00:00Z")
    assert csv.splitlines()[0] == "timestamp, track_number, height_above_ground_meters, state"


def test_word_to_csv_single_letter_V():
    csv = word_to_csv("V", start="2026-01-01T00:00:00Z")
    lines = csv.strip().splitlines()
    assert len(lines) == 1 + 9
    for line in lines[1:]:
        assert line.startswith("2026-01-01T00:00:00Z")


def test_unknown_letter_raises():
    with pytest.raises(KeyError):
        word_to_csv("VX", start="2026-01-01T00:00:00Z")
