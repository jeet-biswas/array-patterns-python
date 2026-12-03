# Find the longest window with equal zero, one, and two counts

Track the pair (count1-count0,count2-count0). Equal prefix states delimit a window containing equal counts of all three symbols. Keep the earliest occurrence of each state to maximize its window length.

Complexity: O(n) expected time, O(n) space.

- [Implementation](../arrays/longest_balanced_ternary.py)
- [Tests](../tests/test_longest_balanced_ternary.py)

Run this exercise: `python -m unittest tests.test_longest_balanced_ternary -v`
