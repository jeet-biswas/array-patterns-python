def longest_repeated_nonoverlapping_subarray(values: list[int]) -> int:
    """Maximum length of equal disjoint contiguous windows; zero if none, no mutation."""
    n = len(values)
    previous = [0]*(n+1)
    best = 0
    for i in range(1, n+1):
        current = [0]*(n+1)
        for j in range(i+1, n+1):
            if values[i-1] == values[j-1]:
                current[j] = min(previous[j-1]+1, j-i)
                best = max(best, current[j])
        previous = current
    return best
