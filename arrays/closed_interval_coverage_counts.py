from bisect import bisect_left, bisect_right


def closed_interval_coverage_counts(intervals: list[tuple[int, int]], queries: list[int]) -> list[int]:
    """Count inclusive [start,end] intervals covering each query; no mutation.

    Reversed endpoints raise ValueError; zero-length intervals and duplicates valid.
    """
    if any(start > end for start, end in intervals): raise ValueError('reversed endpoints')
    starts = sorted(start for start, _ in intervals)
    ends = sorted(end for _, end in intervals)
    return [bisect_right(starts, query)-bisect_left(ends, query) for query in queries]
