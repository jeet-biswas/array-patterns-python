# Count decompositions into opposite-monotone nonnegative arrays

Choose the current first-array value x. Its predecessor y must satisfy both y<=x and previous_total-y>=current_total-x. Prefix sums of the previous DP layer count all y below the smaller bound. M is the largest input value; counts are exact.

Complexity: O(n + sum(values)) arithmetic operations, O(M + 1) space.

- [Implementation](../arrays/count_monotone_sum_decompositions.py)
- [Tests](../tests/test_count_monotone_sum_decompositions.py)

Run this exercise: `python -m unittest tests.test_count_monotone_sum_decompositions -v`
