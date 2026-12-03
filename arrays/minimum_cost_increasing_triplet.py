def minimum_cost_increasing_triplet(values: list[int], costs: list[int]) -> int | None:
    """Minimum costs[i]+costs[j]+costs[k] for i<j<k and values[i]<values[j]<values[k].

    Equal lengths required; signed values/costs allowed. None if impossible; no mutation.
    """
    if len(values) != len(costs): raise ValueError('equal lengths required')
    best = None
    for j in range(1, len(values)-1):
        left = min((costs[i] for i in range(j) if values[i] < values[j]), default=None)
        right = min((costs[k] for k in range(j+1, len(values)) if values[k] > values[j]), default=None)
        if left is not None and right is not None:
            candidate = left+costs[j]+right
            best = candidate if best is None else min(best, candidate)
    return best
