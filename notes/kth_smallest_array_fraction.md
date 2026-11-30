# Select a ranked fraction formed by two sorted positive values

For every denominator, fractions increase with numerator index. Merge these sorted streams with a heap. Fraction comparisons use exact rational arithmetic, and ties use numerator then denominator values; composite inputs with equal fractions are supported.

Complexity: O(n + k log(n + 1)) rational/heap operations, O(n) space.

- [Implementation](../arrays/kth_smallest_array_fraction.py)
- [Tests](../tests/test_kth_smallest_array_fraction.py)

Run this exercise: `python -m unittest tests.test_kth_smallest_array_fraction -v`
