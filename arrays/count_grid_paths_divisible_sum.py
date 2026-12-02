def count_grid_paths_divisible_sum(grid: list[list[int]], modulus: int) -> int:
    """Count right/down corner-to-corner paths with sum divisible by modulus>0.

    Signed rectangular input is unchanged; exact count, no cells returns zero.
    """
    if modulus <= 0: raise ValueError('nonpositive modulus')
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if not c: return 0
    dp = [[0]*modulus for _ in range(c)]
    for i, row in enumerate(grid):
        for j, value in enumerate(row):
            current = [0]*modulus
            if i == 0 and j == 0:
                current[value % modulus] = 1
            else:
                for remainder in range(modulus):
                    ways = dp[j][remainder] if i else 0
                    if j: ways += dp[j-1][remainder]
                    current[(remainder+value) % modulus] += ways
            dp[j] = current
    return dp[-1][0]
