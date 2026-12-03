from bisect import bisect_left


def largest_cross_sum_below(first: list[int], second: list[int], bound: int) -> int | None:
    """Largest a+b strictly below bound with one value from each input; no mutation."""
    ordered = sorted(second)
    best = None
    for value in first:
        index = bisect_left(ordered, bound-value)-1
        if index >= 0:
            total = value+ordered[index]
            best = total if best is None else max(best, total)
    return best
