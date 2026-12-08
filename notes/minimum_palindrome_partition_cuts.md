# Minimize cuts into palindromic array blocks

Precompute whether each interval is a palindrome using equal endpoints and its inner interval. Then minimize the number of palindromic blocks covering every prefix. A nonempty partition with b blocks needs b-1 cuts.

Complexity: O(n squared) time and space.

- [Implementation](../arrays/minimum_palindrome_partition_cuts.py)
- [Tests](../tests/test_minimum_palindrome_partition_cuts.py)

Run this exercise: `python -m unittest tests.test_minimum_palindrome_partition_cuts -v`
