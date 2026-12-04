# Minimize unit changes to set the upper median

Sort a copy and place the target at upper-median index n//2. Values on its left exceeding the target must decrease; values on its right below the target must increase. Adjusting these values exactly to the target attains the necessary cost. Empty arrays have no median.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/minimum_median_adjustment_cost.py)
- [Tests](../tests/test_minimum_median_adjustment_cost.py)

Run this exercise: `python -m unittest tests.test_minimum_median_adjustment_cost -v`
