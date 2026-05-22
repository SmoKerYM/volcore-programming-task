import pytest
from volcore.grid import HEIGHTS, TRACKS, grid_to_state, ALL_OFF

def test_constants():
    assert HEIGHTS == [2.75, 2.25, 1.75, 1.25, 0.75]   # top-to-bottom
    assert TRACKS == [1, 2, 3]                          # left-to-right

def test_grid_to_state_all_off():
    state = grid_to_state([[0]*3 for _ in range(5)])
    assert len(state) == 15
    assert all(v == "off" for v in state.values())

def test_grid_to_state_preserves_position():
    # Single light at top-left → (track=1, height=2.75)
    grid = [[1, 0, 0]] + [[0, 0, 0]] * 4
    state = grid_to_state(grid)
    assert state[(1, 2.75)] == "on"
    assert sum(1 for v in state.values() if v == "on") == 1

def test_grid_to_state_catches_transpose():
    # Top-right ON must map to (track=3, height=2.75), not (track=1, ...)
    grid = [[0, 0, 1]] + [[0, 0, 0]] * 4
    state = grid_to_state(grid)
    assert state[(3, 2.75)] == "on"

def test_invalid_grid_raises():
    with pytest.raises(ValueError):
        grid_to_state([[1, 0, 1]])  # wrong row count
    with pytest.raises(ValueError):
        grid_to_state([[2, 0, 1]] * 5)  # non-binary

def test_all_off_constant():
    assert len(ALL_OFF) == 15
    assert all(v == "off" for v in ALL_OFF.values())
