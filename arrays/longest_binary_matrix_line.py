def longest_binary_matrix_line(grid: list[list[int]]) -> int:
    """Longest contiguous all-one horizontal, vertical, diagonal, or anti-diagonal line.

    Rectangular binary input is unchanged. Empty grids return zero.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if any(v not in (0, 1) for row in grid for v in row): raise ValueError('nonbinary cell')
    vertical = [0]*c
    diagonal = [0]*(c+1)
    anti = [0]*(c+1)
    best = 0
    for row in grid:
        next_diagonal = [0]*(c+1)
        next_anti = [0]*(c+1)
        horizontal = 0
        for j, value in enumerate(row):
            if value:
                horizontal += 1
                vertical[j] += 1
                next_diagonal[j+1] = diagonal[j]+1
                next_anti[j] = anti[j+1]+1
                best = max(best, horizontal, vertical[j], next_diagonal[j+1], next_anti[j])
            else:
                horizontal = vertical[j] = 0
        diagonal, anti = next_diagonal, next_anti
    return best
