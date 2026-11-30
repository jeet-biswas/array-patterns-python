from fractions import Fraction


def maximum_fixed_window_average(values: list[int], width: int) -> Fraction | None:
    """Largest full-window average as an exact Fraction; no mutation.

    Positive width required; no full window -> None.
    """
    if width <= 0: raise ValueError('positive width required')
    if width > len(values): return None
    total = sum(values[i] for i in range(width))
    best = total
    for i in range(width, len(values)):
        total += values[i]-values[i-width]
        best = max(best, total)
    return Fraction(best, width)
