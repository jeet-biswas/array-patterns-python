def max_matrix_points_movement(grid: list[list[int]]) -> int | None:
    """Choose one cell per row, maximizing sum minus absolute column changes.

    Signed rectangular input is unchanged; no cells returns None.
    """
    columns = len(grid[0]) if grid else 0
    if any(len(row) != columns for row in grid): raise ValueError('ragged grid')
    if not grid or not columns: return None
    previous = grid[0][:]
    for row_index in range(1, len(grid)):
        row = grid[row_index]
        best = previous[:]
        for j in range(1, columns): best[j] = max(best[j], best[j-1]-1)
        right = previous[-1]
        for j in range(columns-1, -1, -1):
            right = max(previous[j], right-1)
            best[j] = row[j]+max(best[j], right)
        previous = best
    return max(previous)
