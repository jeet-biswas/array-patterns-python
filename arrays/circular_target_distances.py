def circular_target_distances(values: list[int], target: int) -> list[int | None]:
    """Shortest circular index distance to target at every position; no mutation."""
    n = len(values)
    start = next((i for i, v in enumerate(values) if v == target), None)
    if start is None: return [None]*n
    result = [n]*n
    for direction in (1, -1):
        distance = 0
        for step in range(n):
            i = (start+direction*step) % n
            distance = 0 if values[i] == target else distance+1
            result[i] = min(result[i], distance)
    return result
