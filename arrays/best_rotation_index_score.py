def best_rotation_index_score(values: list[int]) -> int:
    """Smallest left shift maximizing count(value <= new index); no mutation.

    Each value must be in 0..n-1. Empty returns zero.
    """
    n = len(values)
    if any(not 0 <= x < n for x in values): raise ValueError('values outside 0..n-1')
    if not n: return 0
    changes = [0]*(n+1)
    for i, value in enumerate(values):
        if value == 0: continue
        start, end = (i-value+1) % n, (i+1) % n
        if start < end:
            changes[start] += 1
            changes[end] -= 1
        else:
            changes[start] += 1
            changes[n] -= 1
            changes[0] += 1
            changes[end] -= 1
    bad = 0
    best_bad = n+1
    best = 0
    for shift in range(n):
        bad += changes[shift]
        if bad < best_bad: best_bad, best = bad, shift
    return best
