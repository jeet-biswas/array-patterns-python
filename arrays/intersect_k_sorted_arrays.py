def intersect_k_sorted_arrays(rows: list[list[int]]) -> list[int]:
    """Unique ascending intersection; no rows gives [], sortedness assumed, no mutation."""
    if not rows: return []
    shortest = min(range(len(rows)), key=lambda i: len(rows[i]))
    candidates = []
    for value in rows[shortest]:
        if not candidates or value != candidates[-1]: candidates.append(value)
    for index, row in enumerate(rows):
        if index == shortest: continue
        if not candidates: break
        i = j = 0
        following = []
        while i < len(candidates) and j < len(row):
            if candidates[i] < row[j]: i += 1
            elif candidates[i] > row[j]: j += 1
            else:
                following.append(candidates[i])
                i += 1
                j += 1
        candidates = following
    return candidates
