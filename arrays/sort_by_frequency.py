from collections import Counter


def sort_by_frequency(values: list[int]) -> list[int]:
    """Sort by ascending total frequency, then descending numeric value; no mutation."""
    counts = Counter(values)
    return sorted(values, key=lambda v: (counts[v], -v))
