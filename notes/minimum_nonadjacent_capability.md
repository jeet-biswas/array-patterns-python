# Minimize the maximum value among k nonadjacent selections

Binary search the sorted distinct values as capability thresholds. For a threshold, greedily select the earliest allowed index and skip its neighbor. This maximizes the attainable count, so reaching k proves feasibility.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/minimum_nonadjacent_capability.py)
- [Tests](../tests/test_minimum_nonadjacent_capability.py)

Run this exercise: `python -m unittest tests.test_minimum_nonadjacent_capability -v`
