def count_pairs_sum_divisible(values: list[int], modulus: int) -> int:
    """Count i<j with sum divisible by modulus>0; signed values, no mutation."""
    if modulus <= 0: raise ValueError('positive modulus required')
    counts = {}
    total = 0
    for value in values:
        remainder = value % modulus
        total += counts.get((-remainder) % modulus, 0)
        counts[remainder] = counts.get(remainder, 0)+1
    return total
