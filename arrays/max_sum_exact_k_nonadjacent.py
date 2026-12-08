def max_sum_exact_k_nonadjacent(values: list[int], k: int) -> int | None:
    """Maximum sum of exactly k indices with no consecutive pair; signed input, no mutation.

    k>=0 required. Zero selections returns zero; impossible returns None.
    """
    if k < 0: raise ValueError('nonnegative selection count required')
    if k == 0: return 0
    if k > (len(values)+1)//2: return None
    previous = [0]+[None]*k
    before_previous = previous[:]
    for value in values:
        current = previous[:]
        for count in range(1, k+1):
            if before_previous[count-1] is not None:
                score = before_previous[count-1]+value
                current[count] = score if current[count] is None else max(current[count], score)
        before_previous, previous = previous, current
    return previous[k]
