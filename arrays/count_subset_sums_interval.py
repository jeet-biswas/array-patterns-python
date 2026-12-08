from bisect import bisect_left, bisect_right


def count_subset_sums_interval(values: list[int], low: int, high: int) -> int:
    """Count all index subsets with low<=sum<=high, including empty; signed values, no mutation."""
    if low > high: raise ValueError('reversed interval')
    middle = len(values)//2
    def sums(part):
        result = [0]
        for value in part: result += [total+value for total in result]
        return result
    first, second = sums(values[:middle]), sorted(sums(values[middle:]))
    return sum(bisect_right(second, high-total)-bisect_left(second, low-total) for total in first)
