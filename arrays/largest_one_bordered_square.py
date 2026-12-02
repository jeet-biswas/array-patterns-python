def largest_one_bordered_square(grid: list[list[int]]) -> int:
    """Largest area of a square with all-one boundary; interior is unrestricted.

    Rectangular binary input is unchanged. Empty grids return zero.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if any(v not in (0, 1) for row in grid for v in row): raise ValueError('nonbinary cell')
    if not c: return 0
    r = len(grid)
    right = [[0]*(c+1) for _ in range(r+1)]
    down = [[0]*(c+1) for _ in range(r+1)]
    for i in range(r-1, -1, -1):
        for j in range(c-1, -1, -1):
            if grid[i][j]:
                right[i][j] = 1+right[i][j+1]
                down[i][j] = 1+down[i+1][j]
    best = 0
    for i in range(r):
        for j in range(c):
            for side in range(min(right[i][j], down[i][j]), best, -1):
                if right[i+side-1][j] >= side and down[i][j+side-1] >= side:
                    best = side
                    break
    return best*best
