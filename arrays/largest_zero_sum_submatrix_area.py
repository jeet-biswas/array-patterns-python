def largest_zero_sum_submatrix_area(grid: list[list[int]]) -> int:
    """Largest area of a nonempty zero-sum rectangle, or zero if absent.

    Signed rectangular input is unchanged.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if not c: return 0
    r = len(grid)
    best = 0
    for top in range(r):
        sums = [0]*c
        for bottom in range(top, r):
            prefix = 0
            earliest = {0: -1}
            for j in range(c):
                sums[j] += grid[bottom][j]
                prefix += sums[j]
                if prefix in earliest:
                    best = max(best, (bottom-top+1)*(j-earliest[prefix]))
                else:
                    earliest[prefix] = j
    return best
