# Find the exact largest average of a fixed-size window

All candidate windows have the same denominator, so compare their integer sums while sliding. Convert only the best sum to Fraction at the end to retain exactness even for large integers and nonterminating decimal averages.

Complexity: O(n) arithmetic operations, O(1) auxiliary space.

- [Implementation](../arrays/maximum_fixed_window_average.py)
- [Tests](../tests/test_maximum_fixed_window_average.py)

Run this exercise: `python -m unittest tests.test_maximum_fixed_window_average -v`
