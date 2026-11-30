# Minimize pile totals by repeatedly removing half of a pile

One operation removes floor(pile/2), so larger piles offer at least as much immediate reduction. Repeatedly halve the current largest pile using a max heap. Once the maximum is at most one, further operations cannot reduce the total.

Complexity: O(n + k log(n + 1)) heap operations, O(n) space.

- [Implementation](../arrays/minimum_stones_after_halving.py)
- [Tests](../tests/test_minimum_stones_after_halving.py)

Run this exercise: `python -m unittest tests.test_minimum_stones_after_halving -v`
