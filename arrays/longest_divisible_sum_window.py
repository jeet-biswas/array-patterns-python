def longest_divisible_sum_window(values: list[int], modulus: int) -> int:
    """Longest nonempty subarray with sum divisible by positive modulus; no mutation."""
    if modulus <= 0: raise ValueError('positive modulus required')
    first = {0: -1}
    remainder = best = 0
    for i, value in enumerate(values):
        remainder = (remainder+value) % modulus
        if remainder in first: best = max(best, i-first[remainder])
        else: first[remainder] = i
    return best
