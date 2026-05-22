HEIGHTS = [2.75, 2.25, 1.75, 1.25, 0.75]  # top-to-bottom
TRACKS = [1, 2, 3]                         # left-to-right

Grid = list  # list[list[int]], 5 rows × 3 cols


def grid_to_state(grid: Grid) -> dict:
    if len(grid) != 5:
        raise ValueError(f"Grid must have 5 rows, got {len(grid)}")
    state = {}
    for row_idx, row in enumerate(grid):
        height = HEIGHTS[row_idx]
        for col_idx, val in enumerate(row):
            if val not in (0, 1):
                raise ValueError(f"Grid values must be 0 or 1, got {val!r}")
            track = TRACKS[col_idx]
            state[(track, height)] = "on" if val == 1 else "off"
    return state


ALL_OFF = grid_to_state([[0] * 3 for _ in range(5)])
