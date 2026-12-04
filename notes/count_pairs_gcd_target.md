# Count index pairs with a specified GCD using a divisor sieve

Keep positive values divisible by the target and divide them by it. Count pairs divisible by each d, then subtract pairs whose exact GCD is a larger multiple of d. The exact count for one is the answer. M is the largest retained quotient; this method is intended for moderate value ranges.

Complexity: O(n + M log(M + 1)) time, O(n + M) space.

- [Implementation](../arrays/count_pairs_gcd_target.py)
- [Tests](../tests/test_count_pairs_gcd_target.py)

Run this exercise: `python -m unittest tests.test_count_pairs_gcd_target -v`
