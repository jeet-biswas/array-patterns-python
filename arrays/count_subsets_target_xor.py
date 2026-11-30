def count_subsets_target_xor(values: list[int], target: int) -> int:
    """Exact number of index subsets with XOR target, including empty for zero.

    Nonnegative values and target required. Duplicates are distinct indices; no mutation.
    """
    if target < 0 or any(x < 0 for x in values): raise ValueError('nonnegative inputs required')
    counts = {0: 1}
    for value in values:
        following = counts.copy()
        for old, count in counts.items(): following[old ^ value] = following.get(old ^ value, 0)+count
        counts = following
    return counts.get(target, 0)
