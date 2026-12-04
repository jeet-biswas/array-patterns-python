# Find the shortest contiguous window with GCD one

Maintain the shortest ending window for each GCD. Extending a shorter window is always preferable to extending a longer window with the same GCD, so the longer state can be discarded. R is O(1+log(M+1)) for maximum absolute value M.

Complexity: O(n R) expected map/GCD operations, O(R) space.

- [Implementation](../arrays/minimum_subarray_gcd_one_length.py)
- [Tests](../tests/test_minimum_subarray_gcd_one_length.py)

Run this exercise: `python -m unittest tests.test_minimum_subarray_gcd_one_length -v`
