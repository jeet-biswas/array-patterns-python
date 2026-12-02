from collections import deque


def count_bounded_spread_partitions(values: list[int], limit: int) -> int:
    """Count partitions into nonempty contiguous blocks with max-min <= limit.

    Nonnegative limit required. Empty has one partition; no mutation.
    """
    if limit < 0: raise ValueError('nonnegative limit required')
    low, high = deque(), deque()
    left = 0
    prefix = [0, 1]
    ways = 1
    for right, value in enumerate(values):
        while low and values[low[-1]] >= value: low.pop()
        while high and values[high[-1]] <= value: high.pop()
        low.append(right)
        high.append(right)
        while values[high[0]]-values[low[0]] > limit:
            if low[0] == left: low.popleft()
            if high[0] == left: high.popleft()
            left += 1
        ways = prefix[-1]-prefix[left]
        prefix.append(prefix[-1]+ways)
    return ways
