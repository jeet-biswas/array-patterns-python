def minimum_equal_value_distance(values: list[int]) -> int | None:
    """Minimum j-i for i<j with equal values, or None if absent; no mutation."""
    last = {}
    best = None
    for i, value in enumerate(values):
        if value in last:
            distance = i-last[value]
            best = distance if best is None else min(best, distance)
        last[value] = i
    return best
