# Find the closest pair of equal values by index

Store the latest position of each value. Any closest equal pair must be consecutive among that value's occurrences, so compare only with the latest position. Return None when there is no repeated value.

Complexity: O(n) expected time, O(n) space.

- [Implementation](../arrays/minimum_equal_value_distance.py)
- [Tests](../tests/test_minimum_equal_value_distance.py)

Run this exercise: `python -m unittest tests.test_minimum_equal_value_distance -v`
