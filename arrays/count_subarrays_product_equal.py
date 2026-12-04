def count_subarrays_product_equal(values: list[int], target: int) -> int:
    """Count nonempty windows with product exactly target; signed values/zeros, no mutation."""
    previous = {}
    total = 0
    for value in values:
        current = {value: 1}
        for product, count in previous.items():
            product *= value
            current[product] = current.get(product, 0)+count
        total += current.get(target, 0)
        previous = current
    return total
