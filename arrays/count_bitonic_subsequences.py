def count_bitonic_subsequences(values: list[int]) -> int:
    """Count strict rising-then-falling index subsequences with both arms nonempty.

    Length at least three; exact counts, signed input, no mutation.
    """
    n = len(values)
    up, down = [1]*n, [1]*n
    for i in range(n):
        for j in range(i):
            if values[j] < values[i]: up[i] += up[j]
    for i in range(n-1, -1, -1):
        for j in range(i+1, n):
            if values[j] < values[i]: down[i] += down[j]
    return sum((up[i]-1)*(down[i]-1) for i in range(n))
