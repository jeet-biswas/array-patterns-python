def max_adjacent_distance_after_reversal(values: list[int]) -> int:
    """Largest sum of adjacent absolute differences after at most one reversal.

    Signed values supported; input is unchanged.
    """
    if len(values) < 2: return 0
    total = gain = 0
    largest_low = min(values[0], values[1])
    smallest_high = max(values[0], values[1])
    for i in range(len(values)-1):
        a, b = values[i], values[i+1]
        edge = abs(a-b)
        total += edge
        gain = max(gain, abs(values[0]-b)-edge, abs(a-values[-1])-edge)
        largest_low = max(largest_low, min(a, b))
        smallest_high = min(smallest_high, max(a, b))
    return total+max(gain, 2*(largest_low-smallest_high))
