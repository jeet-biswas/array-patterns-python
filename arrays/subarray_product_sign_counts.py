def subarray_product_sign_counts(values: list[int]) -> tuple[int, int, int]:
    """Return (negative, zero, positive) nonempty product counts; no mutation."""
    frequencies = [1, 0]
    parity = negative = positive = 0
    for value in values:
        if value == 0:
            frequencies = [1, 0]
            parity = 0
            continue
        parity ^= value < 0
        positive += frequencies[parity]
        negative += frequencies[1-parity]
        frequencies[parity] += 1
    zero = len(values)*(len(values)+1)//2-negative-positive
    return negative, zero, positive
