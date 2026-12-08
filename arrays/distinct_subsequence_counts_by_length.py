def distinct_subsequence_counts_by_length(values: list[int]) -> list[int]:
    """Counts of distinct value sequences for lengths 0..n, including empty once; no mutation."""
    n = len(values)
    counts = [1]+[0]*n
    last = {}
    for value in values:
        previous = counts[:]
        earlier = last.get(value)
        for length in range(1, n+1):
            counts[length] += previous[length-1]-(earlier[length-1] if earlier is not None else 0)
        last[value] = previous
    return counts
