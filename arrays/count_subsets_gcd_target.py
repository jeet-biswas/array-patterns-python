from math import gcd


def count_subsets_gcd_target(values: list[int], target: int) -> int:
    """Count nonempty index subsets with nonnegative GCD target; signed values/zeros allowed.

    target>=0 required. No mutation; counts are exact.
    """
    if target < 0: raise ValueError('nonnegative target required')
    counts = {}
    for value in values:
        value = abs(value)
        following = counts.copy()
        following[value] = following.get(value, 0)+1
        for divisor, ways in counts.items():
            result = gcd(divisor, value)
            following[result] = following.get(result, 0)+ways
        counts = following
    return counts.get(target, 0)
