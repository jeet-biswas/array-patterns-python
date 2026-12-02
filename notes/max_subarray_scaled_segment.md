# Maximum subarray sum with one optionally scaled inner segment

Track best suffix sums before, during, and after the optional scaled segment. Each new element either extends the current phase or begins the next phase. Starting a new suffix is permitted in the first two phases. Keeping the unscaled state allows no operation.

Complexity: O(n) time, O(1) space.

- [Implementation](../arrays/max_subarray_scaled_segment.py)
- [Tests](../tests/test_max_subarray_scaled_segment.py)

Run this exercise: `python -m unittest tests.test_max_subarray_scaled_segment -v`
