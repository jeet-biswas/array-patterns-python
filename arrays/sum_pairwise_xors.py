def sum_pairwise_xors(values: list[int]) -> int:
    """Exact sum of values[i]^values[j] for i<j; nonnegative values, no mutation."""
    if any(x < 0 for x in values): raise ValueError('nonnegative values required')
    total = 0
    for bit in range(max(values, default=0).bit_length()):
        ones = sum((value >> bit) & 1 for value in values)
        total += (ones*(len(values)-ones)) << bit
    return total
