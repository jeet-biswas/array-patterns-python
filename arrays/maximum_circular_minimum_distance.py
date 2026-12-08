def maximum_circular_minimum_distance(positions: list[int], circumference: int, k: int) -> int | None:
    """Largest minimum clockwise gap among k selected distinct positions in [0,C).

    C>0 and k>=0 required; duplicate/out-of-range positions rejected. k=0 gives zero,
    k=1 gives C, too few positions gives None. Input is unchanged.
    """
    if circumference <= 0 or k < 0: raise ValueError('invalid circumference or count')
    if len(set(positions)) != len(positions) or any(not 0 <= p < circumference for p in positions):
        raise ValueError('distinct positions in range required')
    if k == 0: return 0
    if k > len(positions): return None
    if k == 1: return circumference
    ordered = sorted(positions)
    n = len(ordered)
    doubled = ordered+[p+circumference for p in ordered]
    def feasible(gap):
        for start in range(n):
            last = doubled[start]
            selected = 1
            for i in range(start+1, start+n):
                if doubled[i]-last >= gap:
                    last = doubled[i]
                    selected += 1
                    if selected == k: break
            if selected == k and doubled[start]+circumference-last >= gap: return True
        return False
    low, high = 0, circumference//k
    while low < high:
        middle = (low+high+1)//2
        if feasible(middle): low = middle
        else: high = middle-1
    return low
