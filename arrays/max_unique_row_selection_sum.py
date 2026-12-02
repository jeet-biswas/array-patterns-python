def max_unique_row_selection_sum(rows: list[list[int]]) -> int:
    """Maximum sum choosing at most one per row and at most one of each value.

    Nonnegative values required; ragged and empty rows allowed. Rows may be skipped.
    Input is unchanged. Exponential in the number of rows.
    """
    eligible = {}
    for i, row in enumerate(rows):
        for value in row:
            if value < 0: raise ValueError('negative value')
            eligible.setdefault(value, set()).add(i)
    dp = {0: 0}
    for value, indices in eligible.items():
        next_dp = dict(dp)
        for mask, score in dp.items():
            for i in indices:
                bit = 1 << i
                if not mask & bit:
                    new_mask = mask | bit
                    next_dp[new_mask] = max(next_dp.get(new_mask, 0), score+value)
        dp = next_dp
    return max(dp.values())
