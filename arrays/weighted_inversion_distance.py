def weighted_inversion_distance(values: list[int]) -> int:
    """Sum values[i]-values[j] over i<j with values[i]>values[j]; no mutation."""
    ranks = {v: i+1 for i, v in enumerate(sorted(set(values)))}
    counts, sums = [0]*(len(ranks)+1), [0]*(len(ranks)+1)
    preceding_sum = result = 0
    for seen, value in enumerate(values):
        rank = ranks[value]
        index = rank
        small_count = small_sum = 0
        while index:
            small_count += counts[index]
            small_sum += sums[index]
            index -= index & -index
        result += preceding_sum-small_sum-(seen-small_count)*value
        preceding_sum += value
        index = rank
        while index < len(counts):
            counts[index] += 1
            sums[index] += value
            index += index & -index
    return result
