def sum_all_subarray_xors(values: list[int]) -> int:
    """Exact sum of nonempty subarray XORs; nonnegative values required, no mutation."""
    if any(x < 0 for x in values): raise ValueError('nonnegative values required')
    bits = max(1, max(values, default=0).bit_length())
    ones = [0]*bits
    prefix = total = 0
    count = 1
    for value in values:
        prefix ^= value
        for bit in range(bits):
            if prefix >> bit & 1:
                total += (count-ones[bit]) << bit
                ones[bit] += 1
            else: total += ones[bit] << bit
        count += 1
    return total
