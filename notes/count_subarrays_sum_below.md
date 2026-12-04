# Count signed subarray sums below a strict threshold

Compress prefix sums and process them in index order. For current prefix s, a previous prefix p qualifies exactly when p>s-threshold. A Fenwick tree counts earlier prefixes at or below the boundary, which are subtracted from the number seen. Query before insertion excludes empty windows.

Complexity: O(n log(n + 1)) time, O(n) space.

- [Implementation](../arrays/count_subarrays_sum_below.py)
- [Tests](../tests/test_count_subarrays_sum_below.py)

Run this exercise: `python -m unittest tests.test_count_subarrays_sum_below -v`
