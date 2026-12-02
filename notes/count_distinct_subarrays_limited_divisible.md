# Count distinct subarrays with limited divisible elements

Start a trie walk at each position, stopping once too many divisible elements are included. Every new trie node identifies one previously unseen value sequence. Dictionary operations are expected constant time.

Complexity: O(n²) expected time and space.

- [Implementation](../arrays/count_distinct_subarrays_limited_divisible.py)
- [Tests](../tests/test_count_distinct_subarrays_limited_divisible.py)

Run this exercise: `python -m unittest tests.test_count_distinct_subarrays_limited_divisible -v`
