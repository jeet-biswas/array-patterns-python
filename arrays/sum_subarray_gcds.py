from math import gcd


def sum_subarray_gcds(values: list[int]) -> int:
    """Sum nonnegative GCDs over nonempty windows; gcd of all zeros is zero, no mutation."""
    previous = {}
    total = 0
    for value in values:
        value = abs(value)
        current = {value: 1}
        for divisor, count in previous.items():
            result = gcd(divisor, value)
            current[result] = current.get(result, 0)+count
        total += sum(divisor*count for divisor, count in current.items())
        previous = current
    return total
