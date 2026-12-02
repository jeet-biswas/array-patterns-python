def sort_matrix_diagonals(grid: list[list[int]]) -> list[list[int]]:
    """Return a copy with each top-left to bottom-right diagonal ascending.

    Signed rectangular input is unchanged; empty-row shapes are preserved.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    r = len(grid)
    result = [row[:] for row in grid]
    for i, j in [(i, 0) for i in range(r)]+[(0, j) for j in range(1, c)]:
        length = min(r-i, c-j)
        values = sorted(grid[i+k][j+k] for k in range(length))
        for k, value in enumerate(values): result[i+k][j+k] = value
    return result
