from bisect import bisect_left


def dominance_pair_count(first: list[int], second: list[int]) -> int:
    """Count i<j with first[i]<first[j] and second[i]<second[j]; no mutation.

    Signed values and duplicates allowed; lengths must match.
    """
    if len(first) != len(second): raise ValueError('equal lengths required')
    ranks = {v: i+1 for i, v in enumerate(sorted(set(first)))}
    size = len(ranks)
    coordinates = [[] for _ in range(size+1)]
    for a, b in zip(first, second):
        index = ranks[a]
        while index <= size:
            coordinates[index].append(b)
            index += index & -index
    coordinates = [sorted(set(row)) for row in coordinates]
    trees = [[0]*(len(row)+1) for row in coordinates]
    total = 0
    for a, b in zip(first, second):
        index = ranks[a]-1
        while index:
            inner = bisect_left(coordinates[index], b)
            while inner:
                total += trees[index][inner]
                inner -= inner & -inner
            index -= index & -index
        index = ranks[a]
        while index <= size:
            inner = bisect_left(coordinates[index], b)+1
            while inner < len(trees[index]):
                trees[index][inner] += 1
                inner += inner & -inner
            index += index & -index
    return total
