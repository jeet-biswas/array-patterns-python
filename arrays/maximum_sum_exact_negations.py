def maximum_sum_exact_negations(values: list[int], k: int) -> int:
    """Largest sum after exactly k operations x -> -x on chosen indices; no mutation.

    Indices may repeat. k must be nonnegative; empty input allows only k=0.
    """
    if k < 0 or not values and k: raise ValueError('invalid operation count for input')
    if not values: return 0
    ordered = sorted(values)
    for i, value in enumerate(ordered):
        if value >= 0 or k == 0: break
        ordered[i] = -value
        k -= 1
    total = sum(ordered)
    return total-2*min(abs(x) for x in ordered) if k % 2 else total
