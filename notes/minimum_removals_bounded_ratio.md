# Remove the fewest values so maximum is at most a multiple of minimum

Sort the nonnegative values and keep the longest contiguous sorted window satisfying maximum <= factor*minimum. Any optimal retained subset can include all values between its endpoints, so a two-pointer window suffices.

Complexity: O(n log n) time, O(n) space.

- [Implementation](../arrays/minimum_removals_bounded_ratio.py)
- [Tests](../tests/test_minimum_removals_bounded_ratio.py)

Run this exercise: `python -m unittest tests.test_minimum_removals_bounded_ratio -v`
