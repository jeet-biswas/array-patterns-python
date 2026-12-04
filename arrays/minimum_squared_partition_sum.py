def minimum_squared_partition_sum(values: list[int], k: int) -> int | None:
    """Minimize sum of squared block sums for exactly k nonempty contiguous blocks.

    Signed input, k>=0; empty with k=0 costs zero, impossible gives None. No mutation.
    """
    if k < 0: raise ValueError('nonnegative block count required')
    n = len(values)
    if k > n: return None
    prefix = [0]
    for value in values: prefix.append(prefix[-1]+value)
    previous = [0]+[None]*n
    for groups in range(1, k+1):
        current = [None]*(n+1)
        for end in range(groups, n+1):
            current[end] = min((previous[start]+(prefix[end]-prefix[start])**2
                                for start in range(groups-1, end) if previous[start] is not None), default=None)
        previous = current
    return previous[n]
