from collections import Counter


def multiset_symmetric_difference(first: list[int], second: list[int]) -> list[int]:
    """Sorted unmatched occurrences after equal-value pairs cancel; no mutation."""
    a, b = Counter(first), Counter(second)
    return [v for v in sorted(a.keys() | b.keys()) for _ in range(abs(a[v]-b[v]))]
