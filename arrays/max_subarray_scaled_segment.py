def max_subarray_scaled_segment(values: list[int], factor: int) -> int | None:
    """Best nonempty subarray sum after optionally multiplying one inner segment.

    Signed values and factor allowed; empty -> None. Input is unchanged.
    """
    plain = scaled = after = best = None
    for value in values:
        next_plain = value if plain is None else max(value, plain+value)
        choices = [value*factor]
        if plain is not None: choices.append(plain+value*factor)
        if scaled is not None: choices.append(scaled+value*factor)
        next_scaled = max(choices)
        exits = []
        if scaled is not None: exits.append(scaled+value)
        if after is not None: exits.append(after+value)
        after = max(exits, default=None)
        plain, scaled = next_plain, next_scaled
        candidate = max(plain, scaled, after if after is not None else plain)
        best = candidate if best is None else max(best, candidate)
    return best
