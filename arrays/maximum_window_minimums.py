def maximum_window_minimums(values: list[int]) -> list[int]:
    """For widths 1..n, return the largest minimum of any window; signed values, no mutation."""
    n = len(values)
    answer = [None]*(n+1)
    stack = []
    for right in range(n+1):
        while stack and (right == n or values[stack[-1]] >= values[right]):
            middle = stack.pop()
            left = stack[-1] if stack else -1
            width = right-left-1
            answer[width] = values[middle] if answer[width] is None else max(answer[width], values[middle])
        stack.append(right)
    for width in range(n-1, 0, -1):
        answer[width] = answer[width+1] if answer[width] is None else max(answer[width], answer[width+1])
    return answer[1:]
