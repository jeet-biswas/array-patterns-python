# Maximize the array sum after exactly k sign reversals

Reverse negative values from most negative upward while budget remains. Any leftover pair of reversals can cancel itself on one index; an odd leftover reversal should affect the smallest absolute value. Exact operation count matters when no zero is available.

Complexity: O(n log n) time, O(n) space.

- [Implementation](../arrays/maximum_sum_exact_negations.py)
- [Tests](../tests/test_maximum_sum_exact_negations.py)

Run this exercise: `python -m unittest tests.test_maximum_sum_exact_negations -v`
