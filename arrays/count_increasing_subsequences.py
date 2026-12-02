def count_increasing_subsequences(values: list[int]) -> int:
    """Count all nonempty strictly increasing index subsequences; exact, no mutation."""
    ranks = {value: i+1 for i, value in enumerate(sorted(set(values)))}
    tree = [0]*(len(ranks)+1)
    total = 0
    for value in values:
        index = ranks[value]-1
        ways = 1
        while index:
            ways += tree[index]
            index -= index & -index
        total += ways
        index = ranks[value]
        while index < len(tree):
            tree[index] += ways
            index += index & -index
    return total
