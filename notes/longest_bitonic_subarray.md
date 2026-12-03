# Find the longest strictly rising-then-falling window

Compute the increasing run ending at each index and the decreasing run starting there. Joining them at a peak gives a bitonic window. Either arm may have length zero, so strictly monotone windows and singletons qualify. Equal neighbors break a run.

Complexity: O(n) time, O(n) space.

- [Implementation](../arrays/longest_bitonic_subarray.py)
- [Tests](../tests/test_longest_bitonic_subarray.py)

Run this exercise: `python -m unittest tests.test_longest_bitonic_subarray -v`
