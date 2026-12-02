def count_distinct_subarrays_limited_divisible(values: list[int], limit: int, modulus: int) -> int:
    """Count distinct nonempty value sequences with at most limit multiples of modulus.

    limit>=0 and modulus>0 required. Signed values are allowed. Input is unchanged.
    """
    if limit < 0 or modulus <= 0: raise ValueError('invalid limit or modulus')
    root = {}
    total = 0
    for start in range(len(values)):
        node = root
        divisible = 0
        for end in range(start, len(values)):
            value = values[end]
            divisible += value % modulus == 0
            if divisible > limit: break
            if value not in node:
                node[value] = {}
                total += 1
            node = node[value]
    return total
