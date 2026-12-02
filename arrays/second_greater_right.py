def second_greater_right(values: list[int]) -> list[int | None]:
    """For each value, return the second later element strictly greater than it.

    Greater elements are counted in position order. Missing -> None; no mutation.
    """
    first, second = [], []
    answer = [None]*len(values)
    for i, value in enumerate(values):
        while second and values[second[-1]] < value: answer[second.pop()] = value
        moved = []
        while first and values[first[-1]] < value: moved.append(first.pop())
        second.extend(reversed(moved))
        first.append(i)
    return answer
