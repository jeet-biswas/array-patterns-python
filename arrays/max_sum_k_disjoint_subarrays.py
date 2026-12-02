def max_sum_k_disjoint_subarrays(values: list[int], k: int) -> int | None:
    """Largest total of exactly k disjoint nonempty windows; adjacent windows allowed.

    Nonnegative k required; zero windows -> 0, impossible -> None. No mutation.
    """
    if k < 0: raise ValueError('nonnegative k required')
    if k > len(values): return None
    if k == 0: return 0
    best = [0]+[None]*k
    ending = [None]*(k+1)
    for i, value in enumerate(values):
        for count in range(min(k, i+1), 0, -1):
            options = []
            if ending[count] is not None: options.append(ending[count]+value)
            if best[count-1] is not None: options.append(best[count-1]+value)
            ending[count] = max(options, default=None)
            if ending[count] is not None:
                best[count] = ending[count] if best[count] is None else max(best[count], ending[count])
    return best[k]
