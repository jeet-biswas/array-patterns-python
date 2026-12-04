def maximum_sum_k_min_length_windows(values: list[int], k: int, minimum_length: int) -> int | None:
    """Best sum of exactly k disjoint windows, each length>=minimum_length.

    k>=0 and minimum_length>0 required. Adjacent windows allowed; impossible gives None.
    Signed input is unchanged. Zero windows has score zero.
    """
    if k < 0 or minimum_length <= 0: raise ValueError('invalid count or minimum length')
    n = len(values)
    if k == 0: return 0
    if k*minimum_length > n: return None
    prefix = [0]
    for value in values: prefix.append(prefix[-1]+value)
    previous = [0]*(n+1)
    for _ in range(k):
        current = [None]*(n+1)
        best_start = None
        for end in range(1, n+1):
            start = end-minimum_length
            if start >= 0 and previous[start] is not None:
                score = previous[start]-prefix[start]
                best_start = score if best_start is None else max(best_start, score)
            current[end] = current[end-1]
            if best_start is not None:
                score = prefix[end]+best_start
                current[end] = score if current[end] is None else max(current[end], score)
        previous = current
    return previous[n]
