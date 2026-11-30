from bisect import bisect_left


def right_interval_indices(intervals: list[tuple[int, int]]) -> list[int | None]:
    """For each interval, find j with smallest start[j] >= its end, ties by smallest j.

    None if absent. start<=end required; a zero-length interval may select itself.
    Input is unchanged.
    """
    if any(start > end for start, end in intervals): raise ValueError('reversed endpoints')
    starts = sorted((start, i) for i, (start, _) in enumerate(intervals))
    result = []
    for _, end in intervals:
        at = bisect_left(starts, (end, -1))
        result.append(starts[at][1] if at < len(starts) else None)
    return result
