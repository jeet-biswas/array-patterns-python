def count_decreasing_length_k(values: list[int], k: int) -> int:
    """Count decreasing index subsequences of length k; k>=0, exact counts, no mutation."""
    if k < 0: raise ValueError('nonnegative length required')
    if k == 0: return 1
    if k > len(values): return 0
    ranks = {v: i+1 for i, v in enumerate(sorted(set(values), reverse=True))}
    size = len(ranks)
    trees = [[0]*(size+1) for _ in range(k+1)]
    total = 0
    for seen, value in enumerate(values):
        rank = ranks[value]
        for length in range(min(k, seen+1), 0, -1):
            ways = 1 if length == 1 else 0
            if length > 1:
                index = rank-1
                while index:
                    ways += trees[length-1][index]
                    index -= index & -index
            index = rank
            while index <= size:
                trees[length][index] += ways
                index += index & -index
            if length == k: total += ways
    return total
