def find_subarray_occurrences(values: list[int], pattern: list[int]) -> list[int]:
    """Starting indices of all exact pattern occurrences, including overlaps; no mutation.

    An empty pattern matches indices 0 through len(values).
    """
    if not pattern: return list(range(len(values)+1))
    failure = [0]*len(pattern)
    matched = 0
    for i in range(1, len(pattern)):
        while matched and pattern[i] != pattern[matched]: matched = failure[matched-1]
        if pattern[i] == pattern[matched]: matched += 1
        failure[i] = matched
    result = []
    matched = 0
    for i, value in enumerate(values):
        while matched and value != pattern[matched]: matched = failure[matched-1]
        if value == pattern[matched]: matched += 1
        if matched == len(pattern):
            result.append(i-len(pattern)+1)
            matched = failure[matched-1]
    return result
