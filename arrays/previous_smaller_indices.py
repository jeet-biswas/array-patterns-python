def previous_smaller_indices(values: list[int]) -> list[int | None]:
    """Nearest index j<i with values[j]<values[i], or None for each i; no mutation."""
    stack = []
    result = []
    for i, value in enumerate(values):
        while stack and values[stack[-1]] >= value: stack.pop()
        result.append(stack[-1] if stack else None)
        stack.append(i)
    return result
