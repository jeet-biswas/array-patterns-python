import heapq


def maximum_score_repeated_thirds(values: list[int], k: int) -> int:
    """For k rounds, score a chosen x then replace it by ceil(x/3); maximize total.

    Nonnegative values and k required; empty input permits only k=0. No mutation.
    """
    if k < 0 or any(x < 0 for x in values) or not values and k: raise ValueError('invalid values or rounds')
    heap = [-x for x in values]
    heapq.heapify(heap)
    score = 0
    for _ in range(k):
        value = -heapq.heappop(heap)
        score += value
        heapq.heappush(heap, -((value+2)//3))
    return score
