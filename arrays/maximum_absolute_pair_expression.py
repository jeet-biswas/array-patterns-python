def maximum_absolute_pair_expression(first: list[int], second: list[int]) -> int:
    """Max |first[i]-first[j]|+|second[i]-second[j]|+|i-j|; no mutation.

    Equal lengths required. Empty/singleton returns zero; signed values supported.
    """
    if len(first) != len(second): raise ValueError('equal lengths required')
    if not first: return 0
    answer = 0
    for sign_a in (-1, 1):
        for sign_b in (-1, 1):
            low = high = sign_a*first[0]+sign_b*second[0]
            for i in range(1, len(first)):
                value = sign_a*first[i]+sign_b*second[i]+i
                low, high = min(low, value), max(high, value)
            answer = max(answer, high-low)
    return answer
