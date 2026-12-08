from collections import deque


def minimum_window_hitting_cost(costs: list[int], width: int) -> int:
    """Cheapest index subset intersecting every length-width window; nonnegative costs.

    width>0 required; if width>n there are no constraints and cost is zero. No mutation.
    """
    if width <= 0 or any(v < 0 for v in costs): raise ValueError('positive width and nonnegative costs required')
    n = len(costs)
    if width > n: return 0
    candidates = deque([(-1, 0)])
    best = None
    for i, cost in enumerate(costs):
        while candidates[0][0] < i-width: candidates.popleft()
        score = cost+candidates[0][1]
        if i >= n-width: best = score if best is None else min(best, score)
        while candidates and candidates[-1][1] >= score: candidates.pop()
        candidates.append((i, score))
    return best
