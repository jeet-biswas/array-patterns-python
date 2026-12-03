# Find the largest cross-array pair sum below a bound

Sort the second array. For each first-array value, lower-bound the complementary threshold and select the preceding second-array value. The strict bound excludes equality. Empty inputs or no valid pair return None.

Complexity: O(m log(m + 1) + n log(m + 1)) time, O(m) space.

- [Implementation](../arrays/largest_cross_sum_below.py)
- [Tests](../tests/test_largest_cross_sum_below.py)

Run this exercise: `python -m unittest tests.test_largest_cross_sum_below -v`
