def recover_from_prefix_xors(prefixes: list[int]) -> list[int]:
    """Invert inclusive prefix XORs into the original array; no mutation.

    Nonnegative integer prefixes required; empty input returns [].
    """
    if any(x < 0 for x in prefixes): raise ValueError('nonnegative prefixes required')
    result = []
    previous = 0
    for prefix in prefixes:
        result.append(previous ^ prefix)
        previous = prefix
    return result
