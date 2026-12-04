def minimum_partition_sum_spreads(values: list[int], k: int) -> int | None:
    """Minimum sum of block max-min over exactly k nonempty contiguous blocks.

    k>=0 required; empty with zero blocks costs zero; impossible gives None. No mutation.
    """
    if k < 0: raise ValueError('nonnegative block count required')
    n = len(values)
    if k > n: return None
    previous = [0]+[None]*n
    for groups in range(1, k+1):
        current = [None]*(n+1)
        for end in range(groups, n+1):
            low = high = values[end-1]
            for start in range(end-1, groups-2, -1):
                low, high = min(low, values[start]), max(high, values[start])
                if previous[start] is not None:
                    cost = previous[start]+high-low
                    current[end] = cost if current[end] is None else min(current[end], cost)
        previous = current
    return previous[n]
