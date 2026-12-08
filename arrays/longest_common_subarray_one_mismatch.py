def longest_common_subarray_one_mismatch(first: list[int], second: list[int]) -> int:
    """Longest equal-length contiguous windows differing at at most one position; no mutation."""
    exact, tolerant = [0]*(len(second)+1), [0]*(len(second)+1)
    best = 0
    for value in first:
        next_exact, next_tolerant = [0]*(len(second)+1), [0]*(len(second)+1)
        for j, other in enumerate(second, 1):
            if value == other:
                next_exact[j] = exact[j-1]+1
                next_tolerant[j] = tolerant[j-1]+1
            else: next_tolerant[j] = exact[j-1]+1
            best = max(best, next_tolerant[j])
        exact, tolerant = next_exact, next_tolerant
    return best
