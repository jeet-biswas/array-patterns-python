def max_dot_product_after_reversal(first: list[int], second: list[int]) -> int:
    """Largest dot product after at most one contiguous reversal in first; no mutation.

    Equal lengths required; signed values allowed, empty -> 0.
    """
    if len(first) != len(second): raise ValueError('equal lengths required')
    original = sum(a*b for a, b in zip(first, second))
    best_gain = 0
    for center in range(len(first)):
        for left, right in ((center-1, center+1), (center, center+1)):
            gain = 0
            while left >= 0 and right < len(first):
                gain += first[left]*second[right]+first[right]*second[left]-first[left]*second[left]-first[right]*second[right]
                best_gain = max(best_gain, gain)
                left -= 1
                right += 1
    return original+best_gain
