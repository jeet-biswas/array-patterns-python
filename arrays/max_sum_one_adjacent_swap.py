def max_sum_one_adjacent_swap(values: list[int]) -> int | None:
    """Maximum nonempty subarray sum after at most one adjacent swap; no mutation.

    Signed values supported; empty input returns None.
    """
    n = len(values)
    if not n: return None
    ending, starting = values[:], values[:]
    for i in range(1, n): ending[i] += max(0, ending[i-1])
    for i in range(n-2, -1, -1): starting[i] += max(0, starting[i+1])
    best = max(ending)
    for i in range(n-1):
        best = max(best, values[i+1]+max(0, ending[i-1] if i else 0),
                   values[i]+max(0, starting[i+2] if i+2 < n else 0))
    return best
