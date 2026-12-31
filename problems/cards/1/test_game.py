import unittest

from game import Game, shuffled


class GameTests(unittest.TestCase):
    def test_finds_a_move(self):
        self.assertEqual(Game([1, 7, 10, 2, 2]).moves(), [(0, 1, 2)])

    def test_new_cards_come_from_the_deck(self):
        game = Game([1, 7, 10, 2, 2, 3, 3, 4, 4, 5, 6, 8])
        game.take((0, 1, 2))
        self.assertEqual(game.table, [2, 2, 3, 3, 4, 4, 5, 6, 8])

    def test_wrong_cards(self):
        with self.assertRaises(ValueError):
            Game([1, 2, 3]).take((0, 1, 2))

    def test_there_are_33_cards(self):
        self.assertEqual(len(shuffled()), 33)
