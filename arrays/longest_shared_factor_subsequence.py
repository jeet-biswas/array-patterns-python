from math import gcd


def longest_shared_factor_subsequence(values: list[int]) -> int:
    """Longest index subsequence whose adjacent values have GCD>1; no mutation.

    Signed and zero values allowed. Empty returns zero; every singleton qualifies.
    """
    lengths = [1]*len(values)
    for i, value in enumerate(values):
        for j in range(i):
            if gcd(values[j], value) > 1: lengths[i] = max(lengths[i], lengths[j]+1)
    return max(lengths, default=0)
