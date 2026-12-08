def smallest_unrepresentable_subset_sum(values: list[int]) -> int:
    """Smallest positive integer absent from all index-subset sums; positive inputs, no mutation."""
    if any(v <= 0 for v in values): raise ValueError('positive values required')
    missing = 1
    for value in sorted(values):
        if value > missing: break
        missing += value
    return missing
