def maximum_sum_at_least_length(values: list[int], minimum: int) -> int | None:
    """Maximum nonempty subarray sum of length >= minimum, or None; no mutation.

    Positive minimum required; signed values supported.
    """
    if minimum <= 0: raise ValueError('positive minimum required')
    prefix = [0]
    for value in values: prefix.append(prefix[-1]+value)
    smallest = 0
    best = None
    for end in range(minimum, len(values)+1):
        smallest = min(smallest, prefix[end-minimum])
        candidate = prefix[end]-smallest
        best = candidate if best is None else max(best, candidate)
    return best
