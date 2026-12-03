# Maximize a subarray sum with a limit on negative entries

Maintain the earliest valid start using a sliding count of negative entries. A monotone deque stores candidate prefix sums for valid starts; subtracting the smallest from the current prefix gives the best nonempty sum ending here. Insert the current prefix only after querying.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/maximum_sum_bounded_negative_count.py)
- [Tests](../tests/test_maximum_sum_bounded_negative_count.py)

Run this exercise: `python -m unittest tests.test_maximum_sum_bounded_negative_count -v`
