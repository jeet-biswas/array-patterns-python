# Minimize the range after adding or subtracting k at each index

After sorting, an optimal assignment can add k to a lower prefix and subtract k from the upper suffix. Check every split together with the all-same-direction case, computing the resulting extreme endpoints. Signed values are allowed; results need not remain nonnegative.

Complexity: O(n log n) time, O(n) space.

- [Implementation](../arrays/minimum_range_after_signed_adjustments.py)
- [Tests](../tests/test_minimum_range_after_signed_adjustments.py)

Run this exercise: `python -m unittest tests.test_minimum_range_after_signed_adjustments -v`
