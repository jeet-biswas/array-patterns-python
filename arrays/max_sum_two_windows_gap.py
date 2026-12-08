def max_sum_two_windows_gap(values: list[int], first_width: int, second_width: int, gap: int) -> int | None:
    """Best sum of disjoint windows of the two widths, either order, >=gap unused indices.

    Positive widths and nonnegative gap required. None if impossible; no mutation.
    """
    if first_width <= 0 or second_width <= 0 or gap < 0: raise ValueError('invalid widths or gap')
    if first_width+second_width+gap > len(values): return None
    prefix = [0]
    for value in values: prefix.append(prefix[-1]+value)
    best = None
    for left_width, right_width in ((first_width, second_width), (second_width, first_width)):
        best_left = None
        for start in range(left_width+gap, len(values)-right_width+1):
            end_left = start-gap
            score = prefix[end_left]-prefix[end_left-left_width]
            best_left = score if best_left is None else max(best_left, score)
            total = best_left+prefix[start+right_width]-prefix[start]
            best = total if best is None else max(best, total)
    return best
