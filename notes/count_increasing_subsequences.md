# Count strictly increasing index subsequences of every length

Coordinate-compress values and store counts by ending rank in a Fenwick tree. Each new element starts a singleton and extends every earlier subsequence ending below its rank. Strict rank queries exclude equal values; counts are exact and may be large.

Complexity: O(n log(n + 1)) arithmetic operations, O(n) space.

- [Implementation](../arrays/count_increasing_subsequences.py)
- [Tests](../tests/test_count_increasing_subsequences.py)

Run this exercise: `python -m unittest tests.test_count_increasing_subsequences -v`
