def count_subsequence_embeddings(values: list[int], pattern: list[int]) -> int:
    """Count index subsequences equal to pattern; empty pattern one, no mutation."""
    ways = [1]+[0]*len(pattern)
    for value in values:
        for length in range(len(pattern), 0, -1):
            if value == pattern[length-1]: ways[length] += ways[length-1]
    return ways[-1]
