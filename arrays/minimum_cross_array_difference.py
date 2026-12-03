def minimum_cross_array_difference(first: list[int], second: list[int]) -> int | None:
    """Smallest absolute a-b across the inputs, or None if either is empty; no mutation."""
    if not first or not second: return None
    a, b = sorted(first), sorted(second)
    i = j = 0
    best = abs(a[0]-b[0])
    while i < len(a) and j < len(b):
        best = min(best, abs(a[i]-b[j]))
        if not best: return 0
        if a[i] < b[j]: i += 1
        else: j += 1
    return best
