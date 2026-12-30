import unittest

import orders
import payments
from checkout import checkout
from returns import ReturnError, give_back


class ReturnTests(unittest.TestCase):
    def setUp(self):
        orders.clear()
        payments.clear()
        checkout({"id": "o1", "customer": "ana@example.com", "items": {"mug": 2, "shirt": 1}})

    def test_return_one_thing(self):
        self.assertEqual(give_back("o1", {"mug": 1}), 1250)
        self.assertEqual(payments.paid("o1"), 3650)

    def test_return_everything(self):
        give_back("o1", {"mug": 2, "shirt": 1})
        self.assertEqual(payments.paid("o1"), 0)

    def test_return_too_many(self):
        with self.assertRaises(ReturnError):
            give_back("o1", {"mug": 3})
