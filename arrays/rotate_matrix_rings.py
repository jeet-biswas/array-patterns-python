def rotate_matrix_rings(grid: list[list[int]], shift: int) -> list[list[int]]:
    """Copy and rotate every perimeter ring clockwise by shift positions.

    Signed rectangular input is unchanged. Degenerate row/column rings use their
    left-to-right/top-to-bottom order. Empty shapes are preserved.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    r = len(grid)
    result = [row[:] for row in grid]
    top, left, bottom, right = 0, 0, r-1, c-1
    while top <= bottom and left <= right:
        if top == bottom:
            ring = [(top, j) for j in range(left, right+1)]
        elif left == right:
            ring = [(i, left) for i in range(top, bottom+1)]
        else:
            ring = ([(top, j) for j in range(left, right+1)]
                    +[(i, right) for i in range(top+1, bottom+1)]
                    +[(bottom, j) for j in range(right-1, left-1, -1)]
                    +[(i, left) for i in range(bottom-1, top, -1)])
        offset = shift % len(ring)
        for k, (i, j) in enumerate(ring):
            x, y = ring[(k+offset) % len(ring)]
            result[x][y] = grid[i][j]
        top, left, bottom, right = top+1, left+1, bottom-1, right-1
    return result
