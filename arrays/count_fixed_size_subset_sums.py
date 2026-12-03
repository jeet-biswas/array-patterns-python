def count_fixed_size_subset_sums(values: list[int], k: int, target: int) -> int:
    """Count size-k index subsets summing to target; k>=0, signed input, no mutation."""
    if k < 0: raise ValueError('nonnegative size required')
    if k == 0: return int(target == 0)
    if k > len(values): return 0
    counts = [{} for _ in range(k+1)]
    counts[0][0] = 1
    for i, value in enumerate(values):
        for size in range(min(k, i+1), 0, -1):
            for total, ways in counts[size-1].items():
                new_total = total+value
                counts[size][new_total] = counts[size].get(new_total, 0)+ways
    return counts[k].get(target, 0)
