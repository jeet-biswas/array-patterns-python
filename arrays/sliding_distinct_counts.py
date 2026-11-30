def sliding_distinct_counts(values: list[int], width: int) -> list[int]:
    """Distinct count for every full width-sized window; positive width, no mutation."""
    if width <= 0: raise ValueError('positive width required')
    counts = {}
    result = []
    for i, value in enumerate(values):
        counts[value] = counts.get(value, 0)+1
        if i >= width:
            old = values[i-width]
            counts[old] -= 1
            if counts[old] == 0: del counts[old]
        if i+1 >= width: result.append(len(counts))
    return result
