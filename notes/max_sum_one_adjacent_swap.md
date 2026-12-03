# Maximize a subarray sum after one optional adjacent swap

Precompute best nonempty subarray sums ending and starting at every index. A swap changes a window sum only when exactly one swapped value is inside the window. Such a window ends at the first swapped position or starts at the second. Check these boundary cases and the unchanged optimum.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/max_sum_one_adjacent_swap.py)
- [Tests](../tests/test_max_sum_one_adjacent_swap.py)

Run this exercise: `python -m unittest tests.test_max_sum_one_adjacent_swap -v`
