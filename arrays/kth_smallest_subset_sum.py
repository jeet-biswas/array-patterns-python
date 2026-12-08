import heapq


def kth_smallest_subset_sum(values: list[int], k: int) -> int:
    """One-based kth smallest index-subset sum including empty, nonnegative values, no mutation.

    Require 1<=k<=2**n; equal sums count separately.
    """
    if any(v < 0 for v in values): raise ValueError('nonnegative values required')
    if not 1 <= k <= 1 << len(values): raise ValueError('rank out of range')
    ordered = sorted(values)
    heap = [(0, -1)]
    for rank in range(1, k+1):
        total, last = heapq.heappop(heap)
        if rank == k: return total
        following = last+1
        if following < len(ordered):
            heapq.heappush(heap, (total+ordered[following], following))
            if last >= 0: heapq.heappush(heap, (total-ordered[last]+ordered[following], following))
