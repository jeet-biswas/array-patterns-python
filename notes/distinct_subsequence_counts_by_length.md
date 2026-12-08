# Count distinct value subsequences of every length

Adding value v creates length-k subsequences from all previous length-(k-1) subsequences. Subtract the subsequences already created at the previous occurrence of v, using the DP snapshot immediately before it. Output includes the empty subsequence at length zero. u is the distinct value count; counts are exact.

Complexity: O(n squared) arithmetic operations, O(n u + n) integer slots.

- [Implementation](../arrays/distinct_subsequence_counts_by_length.py)
- [Tests](../tests/test_distinct_subsequence_counts_by_length.py)

Run this exercise: `python -m unittest tests.test_distinct_subsequence_counts_by_length -v`
