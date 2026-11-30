def minimum_all_but_one_increments(values: list[int]) -> int:
    """Fewest moves incrementing exactly n-1 entries by one to make all values equal.

    Signed integers allowed; empty/singleton needs zero moves. No mutation.
    """
    return sum(values)-len(values)*min(values) if values else 0
