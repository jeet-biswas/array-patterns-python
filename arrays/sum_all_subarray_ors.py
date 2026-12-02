def sum_all_subarray_ors(values: list[int]) -> int:
    """Exact sum of nonempty subarray ORs; nonnegative values required, no mutation."""
    if any(x < 0 for x in values): raise ValueError('nonnegative values required')
    bits = max(1, max(values, default=0).bit_length())
    last = [-1]*bits
    total = 0
    for i, value in enumerate(values):
        for bit in range(bits):
            if value >> bit & 1: last[bit] = i
            total += (last[bit]+1) << bit
    return total
