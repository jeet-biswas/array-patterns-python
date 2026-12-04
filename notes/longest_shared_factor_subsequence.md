# Find the longest subsequence whose neighbors share a factor

Use a longest-path DP over increasing indices. Extend an earlier subsequence exactly when its final value and the new value have GCD greater than one. Signed values and zeros use the usual nonnegative GCD, including gcd(0,0)=0.

Complexity: O(n squared) GCD operations, O(n) space.

- [Implementation](../arrays/longest_shared_factor_subsequence.py)
- [Tests](../tests/test_longest_shared_factor_subsequence.py)

Run this exercise: `python -m unittest tests.test_longest_shared_factor_subsequence -v`
