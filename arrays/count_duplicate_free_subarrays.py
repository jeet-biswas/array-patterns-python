def count_duplicate_free_subarrays(values: list[int]) -> int:
    """Count nonempty contiguous subarrays with no duplicate value; no mutation."""
    last = {}
    left = total = 0
    for right, value in enumerate(values):
        left = max(left, last.get(value, -1)+1)
        last[value] = right
        total += right-left+1
    return total
