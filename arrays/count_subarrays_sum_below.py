from bisect import bisect_right


def count_subarrays_sum_below(values: list[int], threshold: int) -> int:
    """Count nonempty windows with sum strictly below threshold; signed input, no mutation."""
    prefixes = [0]
    for value in values: prefixes.append(prefixes[-1]+value)
    ordered = sorted(set(prefixes))
    ranks = {v: i+1 for i, v in enumerate(ordered)}
    tree = [0]*(len(ordered)+1)
    total = 0
    for seen, prefix in enumerate(prefixes):
        index = bisect_right(ordered, prefix-threshold)
        excluded = 0
        while index:
            excluded += tree[index]
            index -= index & -index
        total += seen-excluded
        index = ranks[prefix]
        while index < len(tree):
            tree[index] += 1
            index += index & -index
    return total
