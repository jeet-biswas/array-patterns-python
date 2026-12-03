def run_length_encode(values: list[int]) -> list[tuple[int, int]]:
    """Return (value, positive run length) pairs in input order; no mutation."""
    result = []
    for value in values:
        if result and result[-1][0] == value:
            result[-1] = (value, result[-1][1]+1)
        else: result.append((value, 1))
    return result
