from datetime import datetime, timedelta

from .grid import ALL_OFF, grid_to_state
from .letters import LETTERS

HEADER = "timestamp, track_number, height_above_ground_meters, state"


def compute_diff(before, after):
    """Return [(track, height, state), ...] for positions whose state changed."""
    diff = []
    for (track, height) in sorted(after.keys(), key=lambda k: (k[0], -k[1])):
        new_state = after[(track, height)]
        if before.get((track, height), "off") != new_state:
            diff.append((track, height, new_state))
    return diff


def word_to_csv(word, start="2026-01-01T00:00:00Z"):
    start_dt = datetime.fromisoformat(start.replace("Z", "+00:00"))
    lines = [HEADER]
    state = dict(ALL_OFF)
    for i, ch in enumerate(word.upper()):
        if ch not in LETTERS:
            raise KeyError(f"Letter {ch!r} not defined in LETTERS")
        target = grid_to_state(LETTERS[ch])
        ts = (start_dt + timedelta(seconds=i)).strftime("%Y-%m-%dT%H:%M:%SZ")
        for track, height, new_state in compute_diff(state, target):
            lines.append(f"{ts},{track},{height},{new_state}")
        state = target
    return "\n".join(lines) + "\n"
