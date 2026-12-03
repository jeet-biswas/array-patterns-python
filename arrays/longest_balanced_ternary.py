def longest_balanced_ternary(values: list[int]) -> int:
    """Longest contiguous window with equal counts of 0,1,2; only these values allowed.

    No mutation; no qualifying nonempty window returns zero.
    """
    counts = [0, 0, 0]
    earliest = {(0, 0): -1}
    best = 0
    for i, value in enumerate(values):
        if value not in (0, 1, 2): raise ValueError('ternary values required')
        counts[value] += 1
        state = (counts[1]-counts[0], counts[2]-counts[0])
        if state in earliest: best = max(best, i-earliest[state])
        else: earliest[state] = i
    return best
