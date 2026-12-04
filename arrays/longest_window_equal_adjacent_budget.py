def longest_window_equal_adjacent_budget(values: list[int], budget: int) -> int:
    """Longest window containing at most budget equal adjacent pairs; budget>=0, no mutation."""
    if budget < 0: raise ValueError('nonnegative budget required')
    left = equal = best = 0
    for right, value in enumerate(values):
        if right and values[right-1] == value: equal += 1
        while equal > budget:
            equal -= values[left] == values[left+1]
            left += 1
        best = max(best, right-left+1)
    return best
