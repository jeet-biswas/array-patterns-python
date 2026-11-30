import heapq


def repeated_minimum_multiplication(values: list[int], k: int, multiplier: int) -> list[int]:
    """Repeat k times: multiply the smallest value, ties by earliest index.

    Nonnegative values, k and multiplier required; empty permits only k=0.
    Return a new array in original index order; input is unchanged.
    """
    if k < 0 or multiplier < 0 or any(x < 0 for x in values) or not values and k: raise ValueError('invalid inputs')
    heap = [(value, i) for i, value in enumerate(values)]
    heapq.heapify(heap)
    for _ in range(k):
        value, index = heapq.heappop(heap)
        heapq.heappush(heap, (value*multiplier, index))
    result = [0]*len(values)
    for value, index in heap: result[index] = value
    return result
