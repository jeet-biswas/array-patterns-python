def maximum_target_frequency_after_range_add(values: list[int], target: int) -> int:
    """Maximum target count after optionally adding any integer to one contiguous range.

    Signed input is unchanged. A zero addition is allowed.
    """
    states = {}
    targets = best_gain = 0
    for value in values:
        if value == target:
            targets += 1
            continue
        previous_gain, previous_targets = states.get(value, (0, targets))
        gain = max(1, previous_gain+1-(targets-previous_targets))
        states[value] = (gain, targets)
        best_gain = max(best_gain, gain)
    return targets+best_gain
