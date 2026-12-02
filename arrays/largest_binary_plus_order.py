def largest_binary_plus_order(grid: list[list[int]]) -> int:
    """Largest axis-aligned all-one plus order (center included in each arm).

    Rectangular binary input is unchanged. No ones returns zero.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if any(v not in (0, 1) for row in grid for v in row): raise ValueError('nonbinary cell')
    if not c: return 0
    r = len(grid)
    arms = [[0]*c for _ in range(r)]
    for i in range(r):
        run = 0
        for j in range(c):
            run = run+1 if grid[i][j] else 0
            arms[i][j] = run
        run = 0
        for j in range(c-1, -1, -1):
            run = run+1 if grid[i][j] else 0
            arms[i][j] = min(arms[i][j], run)
    for j in range(c):
        run = 0
        for i in range(r):
            run = run+1 if grid[i][j] else 0
            arms[i][j] = min(arms[i][j], run)
        run = 0
        for i in range(r-1, -1, -1):
            run = run+1 if grid[i][j] else 0
            arms[i][j] = min(arms[i][j], run)
    return max((v for row in arms for v in row), default=0)
