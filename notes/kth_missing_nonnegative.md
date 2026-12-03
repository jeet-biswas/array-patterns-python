# Find the kth missing nonnegative integer

For strictly increasing nonnegative values, values[i]-i counts missing integers through that value. Binary search the first count reaching k. The answer is k-1 plus the number of present values before it. The sorted, distinct, nonnegative precondition is assumed.

Complexity: O(log(n + 1)) time, O(1) space.

- [Implementation](../arrays/kth_missing_nonnegative.py)
- [Tests](../tests/test_kth_missing_nonnegative.py)

Run this exercise: `python -m unittest tests.test_kth_missing_nonnegative -v`
