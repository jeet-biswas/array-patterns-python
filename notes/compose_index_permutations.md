# Compose two index permutations

View each permutation as a function from an index to its destination. Applying first and then second sends i to second[first[i]]. Check that both arrays contain exactly the domain 0 through n-1.

Complexity: O(n) expected time and space.

- [Implementation](../arrays/compose_index_permutations.py)
- [Tests](../tests/test_compose_index_permutations.py)

Run this exercise: `python -m unittest tests.test_compose_index_permutations -v`
