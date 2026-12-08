def array_border_lengths(values: list[int]) -> list[int]:
    """Ascending lengths of nonempty proper prefixes also equal to suffixes; no mutation."""
    failure = [0]*len(values)
    for i in range(1, len(values)):
        border = failure[i-1]
        while border and values[i] != values[border]: border = failure[border-1]
        if values[i] == values[border]: border += 1
        failure[i] = border
    result = []
    border = failure[-1] if failure else 0
    while border:
        result.append(border)
        border = failure[border-1]
    return result[::-1]
