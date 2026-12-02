def minimum_falling_path_different_columns(grid: list[list[int]]) -> int | None:
    """Minimum sum selecting one cell per row, consecutive columns unequal.

    Signed rectangular input is unchanged. Return None if no feasible path.
    """
    columns = len(grid[0]) if grid else 0
    if any(len(row) != columns for row in grid): raise ValueError('ragged grid')
    if not grid or not columns or (columns == 1 and len(grid) > 1): return None
    previous = grid[0][:]
    for row_index in range(1, len(grid)):
        row = grid[row_index]
        first = second = None
        first_index = -1
        for j, value in enumerate(previous):
            if first is None or value < first:
                second, first, first_index = first, value, j
            elif second is None or value < second:
                second = value
        previous = [value+(second if j == first_index else first) for j, value in enumerate(row)]
    return min(previous)
