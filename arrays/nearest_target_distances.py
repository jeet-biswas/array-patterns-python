def nearest_target_distances(values: list[int], target: int) -> list[int | None]:
    """Distance to the closest occurrence of target per position; no mutation."""
    result = [None]*len(values)
    last = None
    for i, value in enumerate(values):
        if value == target: last = i
        if last is not None: result[i] = i-last
    last = None
    for i in range(len(values)-1, -1, -1):
        if values[i] == target: last = i
        if last is not None:
            result[i] = last-i if result[i] is None else min(result[i], last-i)
    return result
