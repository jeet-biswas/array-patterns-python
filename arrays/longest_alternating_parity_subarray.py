def longest_alternating_parity_subarray(values: list[int]) -> int:
    """Longest contiguous window with alternating parity; empty returns zero, no mutation."""
    run = best = 0
    previous = None
    for value in values:
        parity = value % 2
        run = run+1 if previous is not None and parity != previous else 1
        best = max(best, run)
        previous = parity
    return best
