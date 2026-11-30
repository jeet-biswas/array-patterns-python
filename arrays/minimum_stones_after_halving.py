import heapq


def minimum_stones_after_halving(piles: list[int], k: int) -> int:
    """Minimum sum after k rounds replacing a chosen x by ceil(x/2); no mutation.

    Nonnegative piles and k required; empty input permits only k=0.
    """
    if k < 0 or any(x < 0 for x in piles) or not piles and k: raise ValueError('invalid piles or rounds')
    heap = [-x for x in piles]
    heapq.heapify(heap)
    total = sum(piles)
    for _ in range(k):
        value = -heap[0]
        if value <= 1: break
        total -= value//2
        heapq.heapreplace(heap, -((value+1)//2))
    return total
