def longest_frequency_capped_window(values: list[int], k: int) -> int:
    """Longest subarray in which no value appears more than k times; no mutation.

    Nonnegative k required; k=0 returns zero.
    """
    if k < 0: raise ValueError('nonnegative k required')
    counts = {}
    left = best = 0
    for right, value in enumerate(values):
        counts[value] = counts.get(value, 0)+1
        while counts.get(value, 0) > k:
            old = values[left]
            counts[old] -= 1
            if counts[old] == 0: del counts[old]
            left += 1
        best = max(best, right-left+1)
    return best
