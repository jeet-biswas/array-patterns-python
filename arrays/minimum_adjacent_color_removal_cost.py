def minimum_adjacent_color_removal_cost(colors: list[int], costs: list[int]) -> int:
    """Minimum deletion cost leaving no adjacent equal colors; no mutation.

    Equal lengths and nonnegative costs required. Colors are arbitrary integers.
    """
    if len(colors) != len(costs) or any(x < 0 for x in costs): raise ValueError('invalid lengths or costs')
    total = run_sum = run_max = 0
    for i, color in enumerate(colors):
        if i and color != colors[i-1]:
            total += run_sum-run_max
            run_sum = run_max = 0
        run_sum += costs[i]
        run_max = max(run_max, costs[i])
    return total+run_sum-run_max
