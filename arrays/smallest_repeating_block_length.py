def smallest_repeating_block_length(values: list[int]) -> int:
    """Length of shortest prefix whose repetitions exactly form values; empty zero, no mutation."""
    n = len(values)
    if not n: return 0
    failure = [0]*n
    for i in range(1, n):
        matched = failure[i-1]
        while matched and values[i] != values[matched]: matched = failure[matched-1]
        if values[i] == values[matched]: matched += 1
        failure[i] = matched
    period = n-failure[-1]
    return period if n % period == 0 else n
