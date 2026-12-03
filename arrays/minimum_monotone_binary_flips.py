def minimum_monotone_binary_flips(values: list[int]) -> int:
    """Fewest bit flips to obtain zero or more zeros then ones; binary input, no mutation."""
    ones = flips = 0
    for value in values:
        if value not in (0, 1): raise ValueError('binary values required')
        if value: ones += 1
        else: flips = min(flips+1, ones)
    return flips
