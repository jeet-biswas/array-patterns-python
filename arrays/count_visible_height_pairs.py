def count_visible_height_pairs(heights: list[int]) -> int:
    """Count i<j where every intermediate height <= min(heights[i],heights[j]).

    Signed heights and duplicates allowed; adjacent pairs always visible. No mutation.
    """
    stack = []
    total = 0
    for height in heights:
        while stack and stack[-1][0] < height:
            total += stack.pop()[1]
        if stack and stack[-1][0] == height:
            _, count = stack.pop()
            total += count
            if stack: total += 1
            stack.append((height, count+1))
        else:
            if stack: total += 1
            stack.append((height, 1))
    return total
