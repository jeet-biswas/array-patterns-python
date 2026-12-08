# Maximize two fixed-width window sums with a required gap

Try both width orders. As the right window advances, a new left window becomes eligible at the minimum separation. Maintain the best sum among eligible left windows and combine it with the current right window. Prefix sums handle signed values.

Complexity: O(n) time and space.

- [Implementation](../arrays/max_sum_two_windows_gap.py)
- [Tests](../tests/test_max_sum_two_windows_gap.py)

Run this exercise: `python -m unittest tests.test_max_sum_two_windows_gap -v`
