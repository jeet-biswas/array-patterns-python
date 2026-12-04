from math import gcd


def minimum_subarray_gcd_one_length(values: list[int]) -> int | None:
    """Shortest nonempty window with GCD one; signed/zero values allowed, no mutation."""
    previous = {}
    best = None
    for value in values:
        value = abs(value)
        current = {value: 1}
        for divisor, length in previous.items():
            result = gcd(divisor, value)
            current[result] = min(current.get(result, length+1), length+1)
        if 1 in current: best = current[1] if best is None else min(best, current[1])
        previous = current
    return best
