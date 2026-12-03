def count_balanced_ternary_subarrays(values: list[int]) -> int:
    """Count nonempty windows with equal counts of 0,1,2; ternary input only, no mutation."""
    counts = [0, 0, 0]
    frequencies = {(0, 0): 1}
    total = 0
    for value in values:
        if value not in (0, 1, 2): raise ValueError('ternary values required')
        counts[value] += 1
        state = (counts[1]-counts[0], counts[2]-counts[0])
        total += frequencies.get(state, 0)
        frequencies[state] = frequencies.get(state, 0)+1
    return total
