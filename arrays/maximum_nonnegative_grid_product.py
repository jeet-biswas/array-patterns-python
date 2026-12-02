def maximum_nonnegative_grid_product(grid: list[list[int]]) -> int | None:
    """Largest nonnegative right/down path product, or None if none exists.

    Includes both corner cells. Signed rectangular input is unchanged.
    Products are exact, without modular reduction.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if not c: return None
    dp = [None]*c
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            if i == j == 0:
                dp[j] = (value, value)
                continue
            candidates = []
            if i: candidates.extend(v*value for v in dp[j])
            if j: candidates.extend(v*value for v in dp[j-1])
            dp[j] = (min(candidates), max(candidates))
    return dp[-1][1] if dp[-1][1] >= 0 else None
