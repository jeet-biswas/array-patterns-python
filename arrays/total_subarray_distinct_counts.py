def total_subarray_distinct_counts(values: list[int]) -> int:
    """Sum len(set(window)) over all nonempty contiguous windows; no mutation."""
    last = {}
    total = 0
    for i, value in enumerate(values):
        total += (i-last.get(value, -1))*(len(values)-i)
        last[value] = i
    return total
