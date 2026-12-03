def compose_index_permutations(first: list[int], second: list[int]) -> list[int]:
    """Return second[first[i]] for all i; validate equal-sized permutations, no mutation."""
    n = len(first)
    if len(second) != n or set(first) != set(range(n)) or set(second) != set(range(n)):
        raise ValueError('equal-sized index permutations required')
    return [second[i] for i in first]
