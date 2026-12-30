import unittest

import rules
import stolen


def payment(**changes):
    return {"id": "p1", "card": "4000123456789010", "amount": 2500, "country": "NO", "home": "NO", "time": 1000000, **changes}


class RuleTests(unittest.TestCase):
    def setUp(self):
        rules.clear()

    def test_a_normal_payment(self):
        self.assertEqual(rules.decide(payment()), "approve")

    def test_a_stolen_card(self):
        stolen.add("4000123456789010")
        self.assertEqual(rules.decide(payment()), "block")

    def test_another_country(self):
        self.assertEqual(rules.decide(payment(country="FR")), "review")

    def test_a_large_payment(self):
        self.assertEqual(rules.decide(payment(amount=150000)), "review")
