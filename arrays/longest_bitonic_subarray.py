def longest_bitonic_subarray(values: list[int]) -> int:
    """Longest increasing-then-decreasing contiguous window; either arm may be empty.

    Comparisons are strict. Empty input returns zero; no mutation.
    """
    n = len(values)
    if not n: return 0
    up = [1]*n
    for i in range(1, n):
        if values[i] > values[i-1]: up[i] = up[i-1]+1
    down, best = 1, 1
    for i in range(n-1, -1, -1):
        down = down+1 if i+1 < n and values[i] > values[i+1] else 1
        best = max(best, up[i]+down-1)
    return best
