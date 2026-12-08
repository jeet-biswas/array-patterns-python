def longest_palindromic_subarray(values: list[int]) -> tuple[int, int]:
    """Return [start,end) of longest palindrome, ties earliest start; empty (0,0), no mutation."""
    best_start = best_end = 0
    for center in range(len(values)):
        for left, right in ((center, center), (center, center+1)):
            while left >= 0 and right < len(values) and values[left] == values[right]:
                if right-left+1 > best_end-best_start or (right-left+1 == best_end-best_start and left < best_start):
                    best_start, best_end = left, right+1
                left -= 1
                right += 1
    return best_start, best_end
