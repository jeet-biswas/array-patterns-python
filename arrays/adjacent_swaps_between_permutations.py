def adjacent_swaps_between_permutations(source: list[int], target: list[int]) -> int:
    """Minimum adjacent swaps to turn source into target; same distinct values required.

    Neither input is mutated.
    """
    n = len(source)
    if len(target) != n or len(set(source)) != n or set(source) != set(target):
        raise ValueError('arrays must contain the same distinct values')
    positions = {v: i+1 for i, v in enumerate(target)}
    tree = [0]*(n+1)
    total = 0
    for seen, value in enumerate(source):
        rank = positions[value]
        index, smaller = rank, 0
        while index:
            smaller += tree[index]
            index -= index & -index
        total += seen-smaller
        index = rank
        while index <= n:
            tree[index] += 1
            index += index & -index
    return total
