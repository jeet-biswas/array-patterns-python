def sorted_unique_union(first: list[int], second: list[int]) -> list[int]:
    """Unique ascending union of two ascending arrays; sortedness assumed, no mutation."""
    i = j = 0
    result = []
    while i < len(first) or j < len(second):
        if j == len(second) or (i < len(first) and first[i] <= second[j]):
            value = first[i]
            i += 1
        else:
            value = second[j]
            j += 1
        if not result or result[-1] != value: result.append(value)
    return result
