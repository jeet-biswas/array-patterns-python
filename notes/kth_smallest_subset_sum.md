# Select a ranked subset sum with index multiplicities

Sort nonnegative values and explore subset sums with a min-heap. From a subset whose largest index is i, either append i+1 or replace i with i+1. Every nonempty index subset has exactly one parent, so repeated sums retain correct multiplicities. The empty subset is rank one.

Complexity: O(n log(n + 1) + k log(k + 1)) heap operations, O(n + k) space.

- [Implementation](../arrays/kth_smallest_subset_sum.py)
- [Tests](../tests/test_kth_smallest_subset_sum.py)

Run this exercise: `python -m unittest tests.test_kth_smallest_subset_sum -v`
