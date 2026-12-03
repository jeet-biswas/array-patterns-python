def sum_subarray_lengths_target_sum(values: list[int], target: int) -> int:
    """Sum lengths of all nonempty target-sum windows; signed values allowed, no mutation."""
    counts = {0: 1}
    indices = {0: 0}
    prefix = total = 0
    for j, value in enumerate(values, 1):
        prefix += value
        wanted = prefix-target
        total += counts.get(wanted, 0)*j-indices.get(wanted, 0)
        counts[prefix] = counts.get(prefix, 0)+1
        indices[prefix] = indices.get(prefix, 0)+j
    return total
