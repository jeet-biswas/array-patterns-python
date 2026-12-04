from math import lcm


def sum_subarray_lcms(values: list[int]) -> int:
    """Sum nonnegative LCMs of nonempty windows, including signed values and zeros.

    Input is unchanged; a window containing zero has LCM zero.
    """
    previous = {}
    total = 0
    for value in values:
        value = abs(value)
        current = {value: 1}
        for multiple, count in previous.items():
            result = lcm(multiple, value)
            current[result] = current.get(result, 0)+count
        total += sum(multiple*count for multiple, count in current.items())
        previous = current
    return total
