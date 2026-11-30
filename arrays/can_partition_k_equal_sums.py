def can_partition_k_equal_sums(values: list[int], k: int) -> bool:
    """Partition all indices into k nonempty equal-sum groups; no mutation.

    Positive values and positive k required. Empty input or k>n returns False.
    """
    if k <= 0 or any(x <= 0 for x in values): raise ValueError('positive values and k required')
    if not values or k > len(values): return False
    total = sum(values)
    if total % k: return False
    target = total//k
    if max(values) > target: return False
    partial = [-1]*(1 << len(values))
    partial[0] = 0
    for mask in range(len(partial)):
        if partial[mask] < 0: continue
        for i, value in enumerate(values):
            if not mask >> i & 1 and partial[mask]+value <= target:
                partial[mask | (1 << i)] = (partial[mask]+value) % target
    return partial[-1] == 0
