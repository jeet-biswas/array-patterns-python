# Find the longest window alternating odd and even values

Extend the current run only when the current parity differs from the previous parity; otherwise restart at one. Negative integers use the same modulo-two classification as positive integers.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/longest_alternating_parity_subarray.py)
- [Tests](../tests/test_longest_alternating_parity_subarray.py)

Run this exercise: `python -m unittest tests.test_longest_alternating_parity_subarray -v`
