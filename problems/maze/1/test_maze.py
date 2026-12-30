import unittest

from maze import solve


class MazeTests(unittest.TestCase):
    def test_a_corridor(self):
        self.assertEqual(solve(["S  E"]), "RRR")

    def test_around_a_corner(self):
        self.assertEqual(solve(["S##", "  E"]), "DRR")

    def test_no_way_out(self):
        self.assertIsNone(solve(["S#E"]))
