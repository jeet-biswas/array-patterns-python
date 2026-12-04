# Maximize target frequency by adding to one contiguous range

Adding target-v turns occurrences of a chosen value v into targets and removes existing targets inside the range. Maintain a Kadane-style best gain ending at each non-target value occurrence. The number of targets seen since its previous occurrence supplies the intervening penalty. Other values have zero gain, so no per-value full-array scan is needed.

Complexity: O(n) expected time, O(n) space.

- [Implementation](../arrays/maximum_target_frequency_after_range_add.py)
- [Tests](../tests/test_maximum_target_frequency_after_range_add.py)

Run this exercise: `python -m unittest tests.test_maximum_target_frequency_after_range_add -v`
