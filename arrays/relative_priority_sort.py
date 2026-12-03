def relative_priority_sort(values: list[int], priority: list[int]) -> list[int]:
    """Priority values first in listed order, then other values ascending; no mutation.

    Repeated priority values use their first position.
    """
    ranks = {}
    for i, value in enumerate(priority): ranks.setdefault(value, i)
    return sorted(values, key=lambda v: (0, ranks[v]) if v in ranks else (1, v))
