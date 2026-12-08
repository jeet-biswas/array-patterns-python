from math import gcd


def count_pairwise_coprime_subsets(values: list[int]) -> int:
    """Count all index subsets with gcd of every distinct pair equal to one, including empty.

    Signed values and zeros use standard GCD semantics; input is unchanged.
    """
    n = len(values)
    conflicts = [0]*n
    for i in range(n):
        for j in range(i):
            if gcd(values[i], values[j]) != 1: conflicts[i] |= 1 << j
    valid = bytearray(1 << n)
    valid[0] = 1
    total = 1
    for mask in range(1, 1 << n):
        highest = mask.bit_length()-1
        rest = mask ^ (1 << highest)
        if valid[rest] and not conflicts[highest] & rest:
            valid[mask] = 1
            total += 1
    return total
