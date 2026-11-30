import random
import unittest

from arrays.minimum_all_but_one_increments import minimum_all_but_one_increments


class TestMinimumAllButOneIncrements(unittest.TestCase):
    def test_examples(self):
        self.assertEqual(minimum_all_but_one_increments([1, 2, 3]), 3)

    def test_edges(self):
        self.assertEqual(minimum_all_but_one_increments([]), 0)
        self.assertEqual(minimum_all_but_one_increments([-3, -1]), 2)
        self.assertEqual(minimum_all_but_one_increments([7]), 0)

    def test_against_reference(self):
        from collections import deque
        rng = random.Random(349)
        for _ in range(60):
            a = [rng.randrange(-2, 3) for _ in range(rng.randrange(1, 5))]
            initial = tuple(sorted(x-min(a) for x in a))
            queue = deque([(initial, 0)])
            seen = {initial}
            while queue:
                state, distance = queue.popleft()
                if state[-1] == 0:
                    self.assertEqual(minimum_all_but_one_increments(a), distance)
                    break
                for omitted in range(len(state)):
                    changed = [x+int(i != omitted) for i, x in enumerate(state)]
                    smallest = min(changed)
                    following = tuple(sorted(x-smallest for x in changed))
                    if following not in seen:
                        seen.add(following)
                        queue.append((following, distance+1))
