def max_sum_alternating_parity_subsequence(values: list[int]) -> int | None:
    """Maximum nonempty subsequence sum with alternating parity; empty gives None.

    Signed values are supported; input is unchanged.
    """
    best = [None, None]
    for value in values:
        parity = value % 2
        candidate = value
        if best[1-parity] is not None: candidate = max(candidate, best[1-parity]+value)
        best[parity] = candidate if best[parity] is None else max(best[parity], candidate)
    return max((v for v in best if v is not None), default=None)
