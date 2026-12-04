def longest_equal_frequency_prefix(values: list[int]) -> int:
    """Longest prefix whose positive value frequencies become equal after exactly one deletion.

    Deleting a singleton prefix leaves an empty valid multiset. Input is unchanged.
    """
    counts, frequencies = {}, {}
    maximum = best = 0
    for length, value in enumerate(values, 1):
        old = counts.get(value, 0)
        if old: frequencies[old] -= 1
        counts[value] = old+1
        frequencies[old+1] = frequencies.get(old+1, 0)+1
        maximum = max(maximum, old+1)
        if (maximum == 1
            or (frequencies.get(1, 0) == 1 and frequencies[maximum]*maximum+1 == length)
            or (frequencies[maximum] == 1 and frequencies.get(maximum-1, 0)*(maximum-1)+maximum == length)):
            best = length
    return best
