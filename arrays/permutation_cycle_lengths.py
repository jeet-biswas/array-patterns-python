def permutation_cycle_lengths(permutation: list[int]) -> list[int]:
    """Return the containing cycle length for each index; validate domain, no mutation."""
    n = len(permutation)
    if set(permutation) != set(range(n)): raise ValueError('index permutation required')
    result = [0]*n
    for start in range(n):
        if result[start]: continue
        cycle = [start]
        current = permutation[start]
        while current != start:
            cycle.append(current)
            current = permutation[current]
        for index in cycle: result[index] = len(cycle)
    return result
