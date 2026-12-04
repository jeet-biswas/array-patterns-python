def offline_range_mex(values: list[int], queries: list[tuple[int, int]]) -> list[int]:
    """Smallest missing nonnegative integer in each half-open [left,right) range.

    Validate 0<=left<=right<=n. Signed input is unchanged. Empty ranges have MEX zero.
    """
    n = len(values)
    if any(not 0 <= left <= right <= n for left, right in queries): raise ValueError('invalid range')
    size = 1
    while size < n+1: size *= 2
    tree = [n]*(2*size)
    for value in range(n+1): tree[size+value] = -1
    for node in range(size-1, 0, -1): tree[node] = min(tree[2*node], tree[2*node+1])
    result = [0]*len(queries)
    consumed = 0
    for query in sorted(range(len(queries)), key=lambda i: queries[i][1]):
        left, right = queries[query]
        while consumed < right:
            value = values[consumed]
            if 0 <= value <= n:
                node = size+value
                tree[node] = consumed
                node //= 2
                while node:
                    tree[node] = min(tree[2*node], tree[2*node+1])
                    node //= 2
            consumed += 1
        node = 1
        while node < size:
            node = 2*node if tree[2*node] < left else 2*node+1
        result[query] = node-size
    return result
