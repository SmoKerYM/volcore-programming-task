import pytest
from volcore.letters import LETTERS
from volcore.grid import grid_to_state

REQUIRED = set("VOLCOREABTHS")


def test_all_required_letters_present():
    assert REQUIRED.issubset(LETTERS.keys())


@pytest.mark.parametrize("ch", sorted(REQUIRED))
def test_letter_is_valid_grid(ch):
    grid_to_state(LETTERS[ch])  # raises ValueError if malformed


def test_V_matches_colleague_t0():
    assert LETTERS["V"] == [
        [1, 0, 1],
        [1, 0, 1],
        [1, 0, 1],
        [1, 0, 1],
        [0, 1, 0],
    ]


def test_O_matches_colleague_t1():
    assert LETTERS["O"] == [
        [1, 1, 1],
        [1, 0, 1],
        [1, 0, 1],
        [1, 0, 1],
        [1, 1, 1],
    ]


def test_L_matches_colleague_t2():
    assert LETTERS["L"] == [
        [1, 0, 0],
        [1, 0, 0],
        [1, 0, 0],
        [1, 0, 0],
        [1, 1, 1],
    ]


def test_C_matches_colleague_t3():
    assert LETTERS["C"] == [
        [1, 1, 1],
        [1, 0, 0],
        [1, 0, 0],
        [1, 0, 0],
        [1, 1, 1],
    ]


def test_R_matches_colleague_t5():
    assert LETTERS["R"] == [
        [1, 1, 0],
        [1, 0, 1],
        [1, 1, 0],
        [1, 0, 1],
        [1, 0, 1],
    ]
