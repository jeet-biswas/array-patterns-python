def max_sum_after_value_removal(values: list[int]) -> int | None:
    """Best nonempty subarray sum after optionally deleting all occurrences of one value.

    Empty input gives None; signed input is unchanged. A completely deleted array supplies no candidate.
    """
    best = None
    for removed in set(values) | {None}:
        ending = None
        for value in values:
            if value == removed: continue
            ending = value if ending is None else max(value, ending+value)
            best = ending if best is None else max(best, ending)
    return best
