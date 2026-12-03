import heapq


def merge_k_sorted_arrays(rows: list[list[int]]) -> list[int]:
    """Merge ascending rows, preserving duplicate occurrences; no mutation."""
    heap = [(row[0], i, 0) for i, row in enumerate(rows) if row]
    heapq.heapify(heap)
    result = []
    while heap:
        value, row, column = heapq.heappop(heap)
        result.append(value)
        column += 1
        if column < len(rows[row]): heapq.heappush(heap, (rows[row][column], row, column))
    return result
