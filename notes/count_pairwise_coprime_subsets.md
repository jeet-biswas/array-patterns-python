# Count index subsets whose values are pairwise coprime

Precompute each value's conflict mask against earlier indices. A subset is valid when its highest-index element conflicts with none of the other members and the remaining subset is valid. Empty and singleton subsets qualify. This exponential algorithm is intended for small n; bit-mask operations depend on n.

Complexity: O(n squared) GCD operations plus O(2^n) mask operations, O(n + 2^n) space.

- [Implementation](../arrays/count_pairwise_coprime_subsets.py)
- [Tests](../tests/test_count_pairwise_coprime_subsets.py)

Run this exercise: `python -m unittest tests.test_count_pairwise_coprime_subsets -v`
