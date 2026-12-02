def sum_all_subarray_ands(values: list[int]) -> int:
    """Exact sum of nonempty subarray ANDs; nonnegative values required, no mutation."""
    if any(x < 0 for x in values): raise ValueError('nonnegative values required')
    bits = max(1, max(values, default=0).bit_length())
    runs = [0]*bits
    total = 0
    for value in values:
        for bit in range(bits):
            runs[bit] = runs[bit]+1 if value >> bit & 1 else 0
            total += runs[bit] << bit
    return total
