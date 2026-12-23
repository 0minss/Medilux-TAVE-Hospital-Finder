import unittest
from ranking import Candidate, EXAMPLES, rank, score


class TestRanking(unittest.TestCase):
    def test_priority_switch(self):
        self.assertEqual(rank(EXAMPLES, 0.7)[0][0].name, "A")
        self.assertEqual(rank(EXAMPLES, 0.3)[0][0].name, "B")

    def test_single_review(self):
        self.assertLess(score(EXAMPLES[2], 0), score(EXAMPLES[1], 0))

    def test_no_reviews(self):
        self.assertEqual(score(Candidate("D", 1, 0, 0), 0), 0.8)

    def test_tie(self):
        rows = [Candidate(name, 1, 4, 3) for name in "BA"]
        self.assertEqual(rank(rows, 0.5)[0][0].name, "A")

    def test_invalid(self):
        for row in [(-1, 4, 1), (float("nan"), 4, 1), (1, 6, 2), (1, 2, -1)]:
            with self.assertRaises(ValueError):
                score(Candidate("Z", *row), 0.5)
        with self.assertRaises(ValueError):
            score(EXAMPLES[0], 2)
