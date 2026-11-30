import heapq


def smallest_covering_interval_lengths(intervals: list[tuple[int, int]], queries: list[int]) -> list[int | None]:
    """Shortest inclusive integer interval length end-start+1 covering each query.

    None if uncovered. Reversed endpoints raise ValueError; input is unchanged.
    """
    if any(start > end for start, end in intervals): raise ValueError('reversed endpoints')
    ordered = sorted(intervals)
    heap = []
    at = 0
    answers = [None]*len(queries)
    for query, index in sorted((value, i) for i, value in enumerate(queries)):
        while at < len(ordered) and ordered[at][0] <= query:
            start, end = ordered[at]
            heapq.heappush(heap, (end-start+1, end))
            at += 1
        while heap and heap[0][1] < query: heapq.heappop(heap)
        if heap: answers[index] = heap[0][0]
    return answers
