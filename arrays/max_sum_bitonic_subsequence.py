def max_sum_bitonic_subsequence(values: list[int]) -> int | None:
    """Maximum sum of a strictly rising then falling subsequence with both arms nonempty.

    Requires at least three elements; None if impossible. Signed input, no mutation.
    """
    n = len(values)
    up, down = values[:], values[:]
    rising, falling = [None]*n, [None]*n
    for i in range(n):
        for j in range(i):
            if values[j] < values[i]:
                candidate = up[j]+values[i]
                rising[i] = candidate if rising[i] is None else max(rising[i], candidate)
                up[i] = max(up[i], candidate)
    for i in range(n-1, -1, -1):
        for j in range(i+1, n):
            if values[j] < values[i]:
                candidate = down[j]+values[i]
                falling[i] = candidate if falling[i] is None else max(falling[i], candidate)
                down[i] = max(down[i], candidate)
    return max((rising[i]+falling[i]-values[i] for i in range(n)
                if rising[i] is not None and falling[i] is not None), default=None)
