def kth_missing_nonnegative(values: list[int], k: int) -> int:
    """One-based kth missing integer from 0 upward; positive k required, no mutation.

    values must be strictly increasing and nonnegative; this is not checked.
    """
    if k <= 0: raise ValueError('positive k required')
    left, right = 0, len(values)
    while left < right:
        middle = (left+right)//2
        if values[middle]-middle >= k: right = middle
        else: left = middle+1
    return left+k-1
