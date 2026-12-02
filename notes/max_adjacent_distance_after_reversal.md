# Maximize adjacent absolute differences with one reversal

Reversing a segment preserves its internal absolute differences. Check prefix and suffix reversals directly. For an interior reversal, the largest possible gain is twice the positive gap between the largest adjacent-pair minimum and the smallest adjacent-pair maximum.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/max_adjacent_distance_after_reversal.py)
- [Tests](../tests/test_max_adjacent_distance_after_reversal.py)

Run this exercise: `python -m unittest tests.test_max_adjacent_distance_after_reversal -v`
