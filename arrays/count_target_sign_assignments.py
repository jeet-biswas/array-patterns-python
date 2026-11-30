def count_target_sign_assignments(values: list[int], target: int) -> int:
    """Count index-wise +/- assignments with signed sum target; no mutation.

    Signed values allowed. Empty assignment counts once for target zero.
    """
    counts = {0: 1}
    for value in values:
        following = {}
        for total, count in counts.items():
            following[total+value] = following.get(total+value, 0)+count
            following[total-value] = following.get(total-value, 0)+count
        counts = following
    return counts.get(target, 0)
