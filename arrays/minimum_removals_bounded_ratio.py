def minimum_removals_bounded_ratio(values: list[int], factor: int) -> int:
    """Minimum removals leaving max <= factor*min; nonnegative values, factor >= 1.

    Nonempty inputs retain at least one value; empty -> 0. No mutation.
    """
    if factor < 1 or any(x < 0 for x in values): raise ValueError('nonnegative values and factor >= 1 required')
    ordered = sorted(values)
    left = kept = 0
    for right, value in enumerate(ordered):
        while value > factor*ordered[left]: left += 1
        kept = max(kept, right-left+1)
    return len(values)-kept
