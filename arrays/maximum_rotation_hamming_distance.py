def maximum_rotation_hamming_distance(values: list[int]) -> tuple[int, int]:
    """Return (maximum mismatches, smallest left shift); empty -> (0,0). No mutation."""
    best = shift = 0
    for candidate in range(len(values)):
        distance = sum(value != values[(i+candidate) % len(values)] for i, value in enumerate(values))
        if distance > best: best, shift = distance, candidate
    return best, shift
