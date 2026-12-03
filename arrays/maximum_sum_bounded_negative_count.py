from collections import deque


def maximum_sum_bounded_negative_count(values: list[int], limit: int) -> int | None:
    """Best nonempty window sum with at most limit negative entries; limit>=0.

    None if no window qualifies. Zero is nonnegative. Input is unchanged.
    """
    if limit < 0: raise ValueError('nonnegative limit required')
    candidates = deque([(0, 0)])
    left = negatives = prefix = 0
    best = None
    for right, value in enumerate(values):
        prefix += value
        negatives += value < 0
        while negatives > limit:
            negatives -= values[left] < 0
            left += 1
        while candidates and candidates[0][0] < left: candidates.popleft()
        if candidates:
            total = prefix-candidates[0][1]
            best = total if best is None else max(best, total)
        while candidates and candidates[-1][1] >= prefix: candidates.pop()
        candidates.append((right+1, prefix))
    return best
