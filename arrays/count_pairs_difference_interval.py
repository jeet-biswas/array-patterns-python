def count_pairs_difference_interval(values: list[int], low: int, high: int) -> int:
    """Count i<j with low<=abs(values[i]-values[j])<=high; 0<=low<=high, no mutation."""
    if not 0 <= low <= high: raise ValueError('invalid nonnegative interval')
    ordered = sorted(values)
    def at_most(bound):
        if bound < 0: return 0
        left = total = 0
        for right, value in enumerate(ordered):
            while value-ordered[left] > bound: left += 1
            total += right-left
        return total
    return at_most(high)-at_most(low-1)
