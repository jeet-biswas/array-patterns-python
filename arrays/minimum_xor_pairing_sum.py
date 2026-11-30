from functools import lru_cache


def minimum_xor_pairing_sum(first: list[int], second: list[int]) -> int:
    """Minimum sum(first[i]^matched_second[i]) over bijections; no mutation.

    Equal lengths and nonnegative values required. Empty costs zero; exponential DP.
    """
    if len(first) != len(second) or any(x < 0 for a in (first, second) for x in a): raise ValueError('invalid lengths or values')
    n = len(first)
    @lru_cache(None)
    def solve(mask):
        index = mask.bit_count()
        if index == n: return 0
        return min((first[index] ^ second[j])+solve(mask | (1 << j)) for j in range(n) if not mask >> j & 1)
    return solve(0)
