def count_pairs_gcd_target(values: list[int], target: int) -> int:
    """Count i<j with gcd(values[i],values[j])==target; positive inputs/target required.

    No mutation. Uses space proportional to max retained value divided by target.
    """
    if target <= 0 or any(v <= 0 for v in values): raise ValueError('positive values and target required')
    scaled = [v//target for v in values if v % target == 0]
    if len(scaled) < 2: return 0
    maximum = max(scaled)
    frequency = [0]*(maximum+1)
    for value in scaled: frequency[value] += 1
    exact = [0]*(maximum+1)
    for divisor in range(maximum, 0, -1):
        count = sum(frequency[m] for m in range(divisor, maximum+1, divisor))
        exact[divisor] = count*(count-1)//2-sum(exact[m] for m in range(2*divisor, maximum+1, divisor))
    return exact[1]
