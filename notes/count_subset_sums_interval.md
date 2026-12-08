# Count signed index subsets whose sum lies in an interval

Split the input in half and enumerate each half's subset sums, retaining duplicate sums for index multiplicity. Sort one half and binary search its compatible interval for every sum in the other half. Includes the empty subset when zero lies in range; intended for moderate n.

Complexity: O((n + 1) 2^ceil(n/2)) time, O(2^ceil(n/2)) space.

- [Implementation](../arrays/count_subset_sums_interval.py)
- [Tests](../tests/test_count_subset_sums_interval.py)

Run this exercise: `python -m unittest tests.test_count_subset_sums_interval -v`
