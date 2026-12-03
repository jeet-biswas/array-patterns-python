# Sum value differences over every inversion

Compress the values and keep Fenwick trees for preceding counts and sums. Subtract the prefix at or below the current value from the total preceding count and sum. Each larger predecessor contributes predecessor-current to the answer.

Complexity: O(n log(n + 1)) expected time, O(n) space.

- [Implementation](../arrays/weighted_inversion_distance.py)
- [Tests](../tests/test_weighted_inversion_distance.py)

Run this exercise: `python -m unittest tests.test_weighted_inversion_distance -v`
