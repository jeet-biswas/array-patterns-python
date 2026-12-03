def closest_k_sorted_values(values: list[int], target: int, k: int) -> list[int]:
    """Return k closest values ascending; distance ties favor smaller values.

    Ascending input is assumed. Require 0<=k<=n; input is unchanged.
    """
    if not 0 <= k <= len(values): raise ValueError('invalid selection size')
    if k == 0: return []
    left, right = 0, len(values)-k
    while left < right:
        middle = (left+right)//2
        if target-values[middle] > values[middle+k]-target: left = middle+1
        else: right = middle
    return values[left:left+k]
