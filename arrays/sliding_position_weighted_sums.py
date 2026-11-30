def sliding_position_weighted_sums(values: list[int], width: int) -> list[int]:
    """Return sum((j+1)*window[j]) for each full fixed-width window; no mutation.

    Positive width required; width exceeding input length returns [].
    """
    if width <= 0: raise ValueError('positive width required')
    if width > len(values): return []
    total = sum(values[i] for i in range(width))
    weighted = sum((i+1)*values[i] for i in range(width))
    result = [weighted]
    for end in range(width, len(values)):
        weighted += width*values[end]-total
        total += values[end]-values[end-width]
        result.append(weighted)
    return result
