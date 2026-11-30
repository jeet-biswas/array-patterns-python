def minimum_product_pair(values: list[int]) -> int:
    """Smallest product of two distinct indices; at least two values required, no mutation."""
    if len(values) < 2: raise ValueError('at least two values required')
    low_a, low_b = sorted(values[:2])
    high_a, high_b = low_b, low_a
    for i in range(2, len(values)):
        value = values[i]
        if value <= low_a: low_a, low_b = value, low_a
        elif value < low_b: low_b = value
        if value >= high_a: high_a, high_b = value, high_a
        elif value > high_b: high_b = value
    return min(low_a*low_b, high_a*high_b, low_a*high_a)
