from fractions import Fraction
import heapq


def kth_smallest_array_fraction(values: list[int], k: int) -> tuple[int, int]:
    """One-based kth fraction values[i]/values[j], i<j, returning original value pair.

    Strictly increasing positive values required. Equal fractions are ranked by
    numerator then denominator; index pairs count separately. No mutation.
    """
    n = len(values)
    if any(x <= 0 for x in values) or any(values[i-1] >= values[i] for i in range(1, n)) or not 1 <= k <= n*(n-1)//2:
        raise ValueError('sorted distinct positive values and valid rank required')
    heap = [(Fraction(values[0], values[j]), 0, j) for j in range(1, n)]
    heapq.heapify(heap)
    for _ in range(k):
        _, numerator, denominator = heapq.heappop(heap)
        next_index = numerator+1
        if next_index < denominator:
            heapq.heappush(heap, (Fraction(values[next_index], values[denominator]), next_index, denominator))
    return values[numerator], values[denominator]
