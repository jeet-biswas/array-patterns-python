def minimum_median_adjustment_cost(values: list[int], target: int) -> int | None:
    """Minimum total absolute changes making sorted result[n//2] equal target.

    Unit increments/decrements allowed; signed input unchanged. Empty returns None.
    """
    if not values: return None
    ordered = sorted(values)
    middle = len(ordered)//2
    cost = abs(ordered[middle]-target)
    cost += sum(max(0, ordered[i]-target) for i in range(middle))
    cost += sum(max(0, target-ordered[i]) for i in range(middle+1, len(ordered)))
    return cost
