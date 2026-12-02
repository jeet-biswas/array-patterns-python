def sum_all_subarray_sums(values: list[int]) -> int:
    """Exact sum of sums over all nonempty contiguous subarrays; no mutation."""
    return sum(value*(i+1)*(len(values)-i) for i, value in enumerate(values))
