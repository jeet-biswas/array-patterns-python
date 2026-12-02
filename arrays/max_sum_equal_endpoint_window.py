def max_sum_equal_endpoint_window(values: list[int]) -> int | None:
    """Maximum sum of length >= 2 window with equal endpoint values; no mutation.

    Signed values allowed. None if no qualifying window exists.
    """
    smallest = {}
    prefix = 0
    best = None
    for value in values:
        before = prefix
        prefix += value
        if value in smallest:
            candidate = prefix-smallest[value]
            best = candidate if best is None else max(best, candidate)
        smallest[value] = min(smallest.get(value, before), before)
    return best
