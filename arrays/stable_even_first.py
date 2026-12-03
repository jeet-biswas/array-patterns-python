def stable_even_first(values: list[int]) -> list[int]:
    """Return evens followed by odds, preserving order within each group; no mutation."""
    return [v for v in values if v % 2 == 0]+[v for v in values if v % 2 != 0]
