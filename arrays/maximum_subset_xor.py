def maximum_subset_xor(values: list[int]) -> int:
    """Maximum XOR of any subset, allowing empty; nonnegative input required, no mutation."""
    if any(v < 0 for v in values): raise ValueError('nonnegative values required')
    bits = max(values, default=0).bit_length()
    basis = [0]*bits
    for value in values:
        while value:
            bit = value.bit_length()-1
            if basis[bit]: value ^= basis[bit]
            else:
                basis[bit] = value
                break
    result = 0
    for vector in reversed(basis): result = max(result, result ^ vector)
    return result
