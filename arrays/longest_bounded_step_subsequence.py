def longest_bounded_step_subsequence(values: list[int], limit: int) -> int:
    """Longest subsequence with absolute consecutive differences <= limit; no mutation.

    Nonnegative limit required. Empty -> 0.
    """
    if limit < 0: raise ValueError('nonnegative limit required')
    lengths = [1]*len(values)
    for i, value in enumerate(values):
        for j in range(i):
            if abs(value-values[j]) <= limit: lengths[i] = max(lengths[i], lengths[j]+1)
    return max(lengths, default=0)
