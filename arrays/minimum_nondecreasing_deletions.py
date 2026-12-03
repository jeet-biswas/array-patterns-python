from bisect import bisect_right


def minimum_nondecreasing_deletions(values: list[int]) -> int:
    """Fewest deletions leaving a nondecreasing subsequence; signed input, no mutation."""
    tails = []
    for value in values:
        position = bisect_right(tails, value)
        if position == len(tails): tails.append(value)
        else: tails[position] = value
    return len(values)-len(tails)
