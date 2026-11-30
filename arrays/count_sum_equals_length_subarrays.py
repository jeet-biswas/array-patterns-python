def count_sum_equals_length_subarrays(values: list[int]) -> int:
    """Count nonempty subarrays with sum == length; signed integers, no mutation."""
    counts = {0: 1}
    balance = total = 0
    for value in values:
        balance += value-1
        total += counts.get(balance, 0)
        counts[balance] = counts.get(balance, 0)+1
    return total
