def run_length_decode(runs: list[tuple[int, int]]) -> list[int]:
    """Expand (value,count) runs; counts must be positive non-Boolean integers.

    Input is unchanged. Output size equals the sum of counts.
    """
    if any(type(count) is not int or count <= 0 for _, count in runs):
        raise ValueError('positive integer run counts required')
    return [value for value, count in runs for _ in range(count)]
