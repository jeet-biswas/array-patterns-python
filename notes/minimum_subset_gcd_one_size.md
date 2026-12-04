# Find the smallest subset whose GCD is one

For every reachable GCD retain the smallest number of selected indices. Skipping preserves the old state; selecting extends it with one value. A smaller subset dominates larger subsets with the same GCD. R is the number of reachable GCD states.

Complexity: O(n R) expected map/GCD operations, O(R) space.

- [Implementation](../arrays/minimum_subset_gcd_one_size.py)
- [Tests](../tests/test_minimum_subset_gcd_one_size.py)

Run this exercise: `python -m unittest tests.test_minimum_subset_gcd_one_size -v`
