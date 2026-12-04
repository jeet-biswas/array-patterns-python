# Count index subsets with a target GCD

Copy the previous map to represent skipping the current index, then add the singleton and every extension of an earlier nonempty subset. GCD groups merge equal results while retaining index multiplicities. R bounds the reachable GCD states. Exact counts and GCD operations have operand-size-dependent costs.

Complexity: O(n R) expected map/GCD operations, O(R) integer states.

- [Implementation](../arrays/count_subsets_gcd_target.py)
- [Tests](../tests/test_count_subsets_gcd_target.py)

Run this exercise: `python -m unittest tests.test_count_subsets_gcd_target -v`
