def array_edit_distance(first: list[int], second: list[int]) -> int:
    """Minimum unit insertions/deletions/substitutions transforming first to second; no mutation."""
    if len(first) < len(second): first, second = second, first
    previous = list(range(len(second)+1))
    for i, value in enumerate(first, 1):
        current = [i]
        for j, other in enumerate(second, 1):
            current.append(previous[j-1] if value == other else 1+min(previous[j], current[-1], previous[j-1]))
        previous = current
    return previous[-1]
