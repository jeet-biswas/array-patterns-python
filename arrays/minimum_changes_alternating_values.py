from collections import Counter


def minimum_changes_alternating_values(values: list[int]) -> int:
    """Fewest replacements making evens all x and odds all y with x!=y.

    Replacement values may be any integers. Empty/singleton inputs cost zero; no mutation.
    """
    even = Counter(values[::2]).most_common(2)+[(None, 0)]
    odd = Counter(values[1::2]).most_common(2)+[(None, 0)]
    kept = max(a_count+b_count for a, a_count in even for b, b_count in odd
               if a is None or b is None or a != b)
    return len(values)-kept
