def maximum_increasing_grid_moves(grid: list[list[int]]) -> int:
    """Maximum moves from column zero to increasing values one column right.

    Each move changes row by -1, 0, or 1. Rectangular signed input is unchanged.
    No cells returns zero.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if not c: return 0
    r = len(grid)
    frontier = set(range(r))
    moves = 0
    for j in range(1, c):
        following = set()
        for i in frontier:
            for ni in (i-1, i, i+1):
                if 0 <= ni < r and grid[ni][j] > grid[i][j-1]: following.add(ni)
        if not following: break
        frontier = following
        moves += 1
    return moves
