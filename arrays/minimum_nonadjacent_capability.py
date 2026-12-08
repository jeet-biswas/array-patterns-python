def minimum_nonadjacent_capability(values: list[int], k: int) -> int | None:
    """Smallest possible maximum among exactly k nonadjacent values; signed input unchanged.

    k>=0 required. Zero selections conventionally returns zero; impossible returns None.
    """
    if k < 0: raise ValueError('nonnegative selection count required')
    if k == 0: return 0
    if k > (len(values)+1)//2: return None
    candidates = sorted(set(values))
    left, right = 0, len(candidates)-1
    while left < right:
        middle = (left+right)//2
        i = selected = 0
        while i < len(values):
            if values[i] <= candidates[middle]:
                selected += 1
                i += 2
            else: i += 1
        if selected >= k: right = middle
        else: left = middle+1
    return candidates[left]
