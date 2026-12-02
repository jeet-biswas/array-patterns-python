def sum_all_subarray_products(values: list[int]) -> int:
    """Exact sum of products over all nonempty contiguous subarrays; no mutation."""
    ending = total = 0
    for value in values:
        ending = value*(ending+1)
        total += ending
    return total
