# Minimize deletions to make an array nondecreasing

Retain a longest nondecreasing subsequence. The tails array records the smallest final value for each feasible length. Use an upper bound so equal values extend a subsequence rather than replace its last equal element.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/minimum_nondecreasing_deletions.py)
- [Tests](../tests/test_minimum_nondecreasing_deletions.py)

Run this exercise: `python -m unittest tests.test_minimum_nondecreasing_deletions -v`
