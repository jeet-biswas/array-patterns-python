# Stably partition even values before odd values

Collect the even values and then the odd values in their original order. This uses a separate output so stability is straightforward and the input stays unchanged. Negative odd values work with Python remainder.

Complexity: O(n) time and output space.

- [Implementation](../arrays/stable_even_first.py)
- [Tests](../tests/test_stable_even_first.py)

Run this exercise: `python -m unittest tests.test_stable_even_first -v`
