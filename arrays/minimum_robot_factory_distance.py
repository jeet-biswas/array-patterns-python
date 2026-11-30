def minimum_robot_factory_distance(robots: list[int], factories: list[tuple[int, int]]) -> int | None:
    """Minimum total travel distance to assign every robot to a factory.

    Factory tuples are (position,capacity), with nonnegative capacity. Positions may
    be signed or duplicated. None if capacity is insufficient; inputs unchanged.
    """
    if any(capacity < 0 for _, capacity in factories): raise ValueError('nonnegative capacities required')
    if sum(capacity for _, capacity in factories) < len(robots): return None
    ordered = sorted(robots)
    previous = [0]+[None]*len(robots)
    for position, capacity in sorted(factories):
        current = previous.copy()
        for assigned in range(1, len(robots)+1):
            cost = 0
            for count in range(1, min(capacity, assigned)+1):
                cost += abs(ordered[assigned-count]-position)
                if previous[assigned-count] is not None:
                    candidate = previous[assigned-count]+cost
                    current[assigned] = candidate if current[assigned] is None else min(current[assigned], candidate)
        previous = current
    return previous[-1]
