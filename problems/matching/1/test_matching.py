import unittest

from matching import match


def invoice(id, amount, date="2027-01-04"):
    return {"id": id, "amount": amount, "date": date}


def line(id, amount, text, date="2027-01-06"):
    return {"id": id, "amount": amount, "text": text, "date": date}


class MatchingTests(unittest.TestCase):
    def test_paid(self):
        result = match([invoice("INV-1001", 120050)], [line("b1", "1,200.50", "inv1001 thanks")])
        self.assertEqual(result, {"paid": [("INV-1001", "b1")], "wrong": [], "unpaid": [], "unknown": []})

    def test_not_paid(self):
        result = match([invoice("INV-1001", 4000)], [line("b1", "12.00", "Coffee")])
        self.assertEqual(result, {"paid": [], "wrong": [], "unpaid": ["INV-1001"], "unknown": ["b1"]})
