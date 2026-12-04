from math import gcd


def minimum_subset_gcd_one_size(values: list[int]) -> int | None:
    """Smallest nonempty index subset size with GCD one, or None; signed/zero input allowed.

    Input is unchanged.
    """
    sizes = {}
    for value in values:
        value = abs(value)
        following = sizes.copy()
        following[value] = 1
        for divisor, size in sizes.items():
            result = gcd(divisor, value)
            following[result] = min(following.get(result, size+1), size+1)
        sizes = following
        if sizes.get(1) == 1: return 1
    return sizes.get(1)
