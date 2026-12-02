def minimum_trimmed_partition_cost(values: list[int], base: int) -> int:
    """Minimum partition cost: base per segment plus occurrences of repeated values.

    Singleton values in a segment contribute no penalty. base must be nonnegative.
    Empty input costs zero; input is unchanged.
    """
    if base < 0: raise ValueError('negative base cost')
    dp = [0]
    for end in range(1, len(values)+1):
        counts = {}
        penalty = 0
        best = None
        for start in range(end-1, -1, -1):
            value = values[start]
            counts[value] = counts.get(value, 0)+1
            if counts[value] == 2: penalty += 2
            elif counts[value] > 2: penalty += 1
            cost = dp[start]+base+penalty
            best = cost if best is None else min(best, cost)
        dp.append(best)
    return dp[-1]
