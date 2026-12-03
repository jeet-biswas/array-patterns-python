def alternate_signs_stably(values: list[int], nonnegative_first: bool = True) -> list[int]:
    """Alternate signs while both groups remain; append leftovers stably, no mutation."""
    positive = [v for v in values if v >= 0]
    negative = [v for v in values if v < 0]
    first, second = (positive, negative) if nonnegative_first else (negative, positive)
    result = []
    paired = min(len(first), len(second))
    for i in range(paired): result.extend((first[i], second[i]))
    result.extend(first[paired:])
    result.extend(second[paired:])
    return result
