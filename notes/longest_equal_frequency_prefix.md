# Find the longest prefix equalized by deleting one occurrence

Track value frequencies and how many values have each frequency. Exactly one deletion works when all counts are one, when a single singleton can be removed leaving equal counts, or when one value is one occurrence above every other count. These conditions are checked using the maximum frequency and frequency histogram.

Complexity: O(n) expected time and space.

- [Implementation](../arrays/longest_equal_frequency_prefix.py)
- [Tests](../tests/test_longest_equal_frequency_prefix.py)

Run this exercise: `python -m unittest tests.test_longest_equal_frequency_prefix -v`
