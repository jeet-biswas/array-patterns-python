def minimum_partition_max_spread(values: list[int], k: int) -> int | None:
    """Minimum largest max-min over exactly k nonempty contiguous blocks; signed input.

    k>=0 required. Empty input with k=0 returns zero; impossible returns None. No mutation.
    """
    if k < 0: raise ValueError('nonnegative block count required')
    if k == 0: return 0 if not values else None
    if k > len(values): return None
    left, right = 0, max(values)-min(values)
    while left < right:
        limit = (left+right)//2
        groups = 1
        low = high = values[0]
        for value in values:
            next_low, next_high = min(low, value), max(high, value)
            if next_high-next_low > limit:
                groups += 1
                low = high = value
            else: low, high = next_low, next_high
        if groups <= k: right = limit
        else: left = limit+1
    return left
