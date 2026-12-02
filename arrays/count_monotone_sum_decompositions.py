def count_monotone_sum_decompositions(values: list[int]) -> int:
    """Count nonnegative arrays a,b with a[i]+b[i]=values[i], a nondecreasing, b nonincreasing.

    Nonnegative input required; empty has one decomposition. No mutation.
    """
    if any(x < 0 for x in values): raise ValueError('nonnegative values required')
    if not values: return 1
    previous = [1]*(values[0]+1)
    for i in range(1, len(values)):
        prefix = [0]
        for count in previous: prefix.append(prefix[-1]+count)
        current = []
        for x in range(values[i]+1):
            limit = min(x, values[i-1]-values[i]+x)
            current.append(prefix[min(limit+1, len(previous))] if limit >= 0 else 0)
        previous = current
    return sum(previous)
