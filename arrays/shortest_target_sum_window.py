def shortest_target_sum_window(values: list[int], target: int) -> tuple[int, int] | None:
    """Shortest nonempty target-sum window as [start,end), ties by earliest start.

    Signed input, no mutation; None if no window qualifies.
    """
    latest = {0: 0}
    prefix = 0
    best = None
    for end, value in enumerate(values, 1):
        prefix += value
        if prefix-target in latest:
            start = latest[prefix-target]
            candidate = (end-start, start, end)
            if best is None or candidate < best: best = candidate
        latest[prefix] = end
    return None if best is None else (best[1], best[2])
