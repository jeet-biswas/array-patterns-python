def minimum_initial_grid_health(grid: list[list[int]]) -> int | None:
    """Minimum initial positive health staying >=1 after every right/down cell.

    Each signed cell value is added to health, including start and finish.
    Rectangular input is unchanged. No cells returns None.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if not c: return None
    dp = [None]*(c+1)
    dp[c-1] = 1
    for i in range(len(grid)-1, -1, -1):
        for j in range(c-1, -1, -1):
            successors = [v for v in (dp[j], dp[j+1]) if v is not None]
            dp[j] = max(1, min(successors)-grid[i][j])
    return dp[0]
