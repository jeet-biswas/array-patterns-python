def minimum_delete_sum_equal_arrays(first: list[int], second: list[int]) -> int:
    """Minimum sum of deleted values making inputs equal; nonnegative values, no mutation."""
    if any(v < 0 for v in first) or any(v < 0 for v in second): raise ValueError('nonnegative values required')
    previous = [0]
    for value in second: previous.append(previous[-1]+value)
    for value in first:
        current = [previous[0]+value]
        for j, other in enumerate(second, 1):
            current.append(previous[j-1] if value == other else min(previous[j]+value, current[-1]+other))
        previous = current
    return previous[-1]
