# Longest subarray whose sum is divisible by a modulus

Equal prefix-sum remainders enclose a divisible-sum window. Store the earliest position for each remainder to maximize the distance to every later matching prefix. Python remainder semantics handle negative input values.

Complexity: Expected O(n) time, O(min(n, m)) space.

- [Implementation](../arrays/longest_divisible_sum_window.py)
- [Tests](../tests/test_longest_divisible_sum_window.py)

Run this exercise: `python -m unittest tests.test_longest_divisible_sum_window -v`
