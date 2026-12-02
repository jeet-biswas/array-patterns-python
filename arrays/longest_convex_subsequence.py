def longest_convex_subsequence(values: list[int]) -> int:
    """Longest subsequence with strictly increasing consecutive differences.

    Length zero, one, or two is vacuously valid. Signed values allowed; no mutation.
    """
    n = len(values)
    if n < 3: return n
    lengths = [[2]*n for _ in range(n)]
    best = 2
    for middle in range(n):
        for right in range(middle+1, n):
            for left in range(middle):
                if values[middle]-values[left] < values[right]-values[middle]:
                    lengths[middle][right] = max(lengths[middle][right], lengths[left][middle]+1)
            best = max(best, lengths[middle][right])
    return best
