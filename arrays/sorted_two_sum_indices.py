def sorted_two_sum_indices(values: list[int], target: int) -> tuple[int, int] | None:
    """Lexicographically smallest i<j with target sum, or None; ascending input assumed.

    Input is unchanged.
    """
    left, right = 0, len(values)-1
    while left < right:
        total = values[left]+values[right]
        if total < target: left += 1
        elif total > target: right -= 1
        else:
            while right > left+1 and values[right-1] == values[right]: right -= 1
            return left, right
    return None
