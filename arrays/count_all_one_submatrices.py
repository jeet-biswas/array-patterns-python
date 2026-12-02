def count_all_one_submatrices(grid: list[list[int]]) -> int:
    """Count nonempty axis-aligned rectangles made entirely of ones.

    Rectangular binary input is unchanged; empty grids return zero.
    """
    c = len(grid[0]) if grid else 0
    if any(len(row) != c for row in grid): raise ValueError('ragged grid')
    if any(v not in (0, 1) for row in grid for v in row): raise ValueError('nonbinary cell')
    heights = [0]*c
    total = 0
    for row in grid:
        stack = []
        running = 0
        for j, value in enumerate(row):
            heights[j] = heights[j]+1 if value else 0
            height, count = heights[j], 1
            while stack and stack[-1][0] >= height:
                old_height, old_count = stack.pop()
                running -= old_height*old_count
                count += old_count
            stack.append((height, count))
            running += height*count
            total += running
    return total
