def maximum_increasing_triplet_sum(values: list[int]) -> int | None:
    """Largest a[i]+a[j]+a[k] for i<j<k and a[i]<a[j]<a[k], or None.

    Signed values allowed; input is unchanged.
    """
    ranks = {x: i+1 for i, x in enumerate(sorted(set(values)))}
    tree = [None]*(len(ranks)+1)
    suffix = [None]*(len(values)+1)
    for i in range(len(values)-1, -1, -1):
        suffix[i] = values[i] if suffix[i+1] is None else max(values[i], suffix[i+1])
    best = None
    for i, value in enumerate(values):
        rank = ranks[value]
        at = rank-1
        smaller = None
        while at:
            if tree[at] is not None: smaller = tree[at] if smaller is None else max(smaller, tree[at])
            at -= at & -at
        if smaller is not None and suffix[i+1] is not None and suffix[i+1] > value:
            candidate = smaller+value+suffix[i+1]
            best = candidate if best is None else max(best, candidate)
        while rank < len(tree):
            tree[rank] = value if tree[rank] is None else max(tree[rank], value)
            rank += rank & -rank
    return best
