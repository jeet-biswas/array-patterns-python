def circular_window_sums(values: list[int], width: int) -> list[int]:
    """One sum per circular start; requires 0 <= width <= n. No mutation.

    Width zero produces n zeros; empty input with width zero returns [].
    """
    n = len(values)
    if not 0 <= width <= n: raise ValueError('invalid width')
    if not n: return []
    total = sum(values[i] for i in range(width))
    result = [total]
    for start in range(1, n):
        total += values[(start+width-1) % n]-values[start-1]
        result.append(total)
    return result
