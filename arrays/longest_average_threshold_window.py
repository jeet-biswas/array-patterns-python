def longest_average_threshold_window(values: list[int], threshold: int) -> int:
    """Longest nonempty window with average >= threshold, or zero; no mutation.

    Integer inputs use exact arithmetic, including negative values and thresholds.
    """
    prefix = [0]
    for value in values: prefix.append(prefix[-1]+value-threshold)
    starts = []
    for i, total in enumerate(prefix):
        if not starts or total < prefix[starts[-1]]: starts.append(i)
    best = 0
    for end in range(len(values), -1, -1):
        while starts and prefix[end] >= prefix[starts[-1]]:
            best = max(best, end-starts.pop())
    return best
