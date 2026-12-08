# Count index embeddings of an array pattern

Maintain the number of ways to match each pattern prefix. Visit pattern positions backwards for every input value so a single index cannot satisfy multiple pattern positions. The empty pattern has one embedding. Counts are exact; integer costs grow with bit length.

Complexity: O(n m + n + m) arithmetic operations, O(m + 1) integer slots.

- [Implementation](../arrays/count_subsequence_embeddings.py)
- [Tests](../tests/test_count_subsequence_embeddings.py)

Run this exercise: `python -m unittest tests.test_count_subsequence_embeddings -v`
