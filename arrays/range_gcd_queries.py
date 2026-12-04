from math import gcd


def range_gcd_queries(values: list[int], queries: list[tuple[int, int]]) -> list[int]:
    """GCD for each half-open range; 0<=left<=right<=n, empty GCD zero, no mutation."""
    n = len(values)
    if any(not 0 <= left <= right <= n for left, right in queries): raise ValueError('invalid range')
    table = [[abs(v) for v in values]]
    width = 2
    while width <= n:
        previous = table[-1]
        half = width//2
        table.append([gcd(previous[i], previous[i+half]) for i in range(n-width+1)])
        width *= 2
    result = []
    for left, right in queries:
        length = right-left
        if not length:
            result.append(0)
            continue
        level = length.bit_length()-1
        result.append(gcd(table[level][left], table[level][right-(1 << level)]))
    return result
