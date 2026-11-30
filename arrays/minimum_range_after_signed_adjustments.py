def minimum_range_after_signed_adjustments(values: list[int], k: int) -> int:
    """Each element must become x+k or x-k; return smallest final max-min.

    Nonnegative k required; empty/singleton returns zero. Input is unchanged.
    """
    if k < 0: raise ValueError('nonnegative k required')
    if len(values) < 2: return 0
    ordered = sorted(values)
    best = ordered[-1]-ordered[0]
    for split in range(1, len(ordered)):
        maximum = max(ordered[split-1]+k, ordered[-1]-k)
        minimum = min(ordered[0]+k, ordered[split]-k)
        best = min(best, maximum-minimum)
    return best
