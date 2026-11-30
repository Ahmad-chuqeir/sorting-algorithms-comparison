import unittest
from random import Random
from heapsort import heapsort
from powersort import powersort

class SortingTests(unittest.TestCase):
    def test_examples(self):
        for method in (heapsort, powersort):
            for original in ([], [1], [3, 7, 9, 1, 4, 8, 2, 5, 6], [4, 4, -1], list(range(20)), list(range(20, 0, -1))):
                a = original.copy()
                method(a)
                self.assertEqual(a, sorted(original))

    def test_random(self):
        rng = Random(42)
        for n in range(200):
            original = [rng.randrange(-30, 30) for _ in range(n)]
            for method in (heapsort, powersort):
                a = original.copy()
                method(a)
                self.assertEqual(a, sorted(original))

if __name__ == '__main__':
    unittest.main()
