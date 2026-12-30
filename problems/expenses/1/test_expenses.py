import unittest

from expenses import balances


class BalanceTests(unittest.TestCase):
    def test_two_people_share_dinner(self):
        dinner = {"paid_by": "ana", "amount": 3000, "for": ["ana", "ben"]}
        self.assertEqual(balances([dinner]), {"ana": 1500, "ben": -1500})

    def test_expenses_add_up(self):
        dinner = {"paid_by": "ana", "amount": 3000, "for": ["ana", "ben"]}
        taxi = {"paid_by": "ben", "amount": 1000, "for": ["ana", "ben"]}
        self.assertEqual(balances([dinner, taxi]), {"ana": 1000, "ben": -1000})
