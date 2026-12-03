from collections import deque


def count_subarrays_exact_range(values: list[int], difference: int) -> int:
    """Count nonempty windows with max-min exactly difference>=0; no mutation."""
    if difference < 0: raise ValueError('nonnegative difference required')
    def at_most(bound):
        if bound < 0: return 0
        low, high = deque(), deque()
        left = total = 0
        for right, value in enumerate(values):
            while low and values[low[-1]] >= value: low.pop()
            while high and values[high[-1]] <= value: high.pop()
            low.append(right)
            high.append(right)
            while values[high[0]]-values[low[0]] > bound:
                if low[0] == left: low.popleft()
                if high[0] == left: high.popleft()
                left += 1
            total += right-left+1
        return total
    return at_most(difference)-at_most(difference-1)
