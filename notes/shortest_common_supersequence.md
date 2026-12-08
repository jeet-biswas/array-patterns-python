# Reconstruct a shortest common array supersequence

Build suffix supersequence lengths. Matching values share one output position; otherwise choose the next value whose remaining suffix is cheaper. Equal-cost choices take from the first array, making reconstruction deterministic without promising lexicographic minimality.

Complexity: O((n + 1)(m + 1)) time and space.

- [Implementation](../arrays/shortest_common_supersequence.py)
- [Tests](../tests/test_shortest_common_supersequence.py)

Run this exercise: `python -m unittest tests.test_shortest_common_supersequence -v`
