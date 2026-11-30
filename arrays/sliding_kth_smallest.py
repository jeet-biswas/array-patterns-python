from bisect import bisect_left, insort


def sliding_kth_smallest(values: list[int], width: int, rank: int) -> list[int]:
    """One-based rank in each full window; duplicates count separately, no mutation.

    Requires 1 <= rank <= width. Width exceeding input length returns [].
    """
    if not 1 <= rank <= width: raise ValueError('invalid width or rank')
    if width > len(values): return []
    ordered = sorted(values[:width])
    result = [ordered[rank-1]]
    for i in range(width, len(values)):
        ordered.pop(bisect_left(ordered, values[i-width]))
        insort(ordered, values[i])
        result.append(ordered[rank-1])
    return result
