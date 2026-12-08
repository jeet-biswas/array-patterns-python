def minimum_peak_increments(values: list[int], k: int) -> int | None:
    """Minimum unit increments to obtain at least k strict interior peaks; k>=0.

    Endpoints cannot be peaks. None if impossible. Signed input is unchanged.
    """
    if k < 0: raise ValueError('nonnegative peak count required')
    if k == 0: return 0
    costs = [max(0, max(values[i-1], values[i+1])+1-values[i]) for i in range(1, len(values)-1)]
    if k > (len(costs)+1)//2: return None
    previous = [0]*(len(costs)+1)
    for _ in range(k):
        current = [None]*(len(costs)+1)
        for end in range(1, len(costs)+1):
            current[end] = current[end-1]
            before = previous[max(0, end-2)]
            if before is not None:
                cost = before+costs[end-1]
                current[end] = cost if current[end] is None else min(current[end], cost)
        previous = current
    return previous[-1]
