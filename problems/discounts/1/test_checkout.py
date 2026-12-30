import unittest

import orders
import payments
from checkout import CheckoutError, checkout


def request(id="o1", customer="ana@example.com", **items):
    return {"id": id, "customer": customer, "items": items}


class CheckoutTests(unittest.TestCase):
    def setUp(self):
        orders.clear()
        payments.clear()

    def test_takes_payment(self):
        checkout(request(mug=2, poster=1))
        self.assertEqual(payments.paid("o1"), 3490)

    def test_declined_card(self):
        payments.decline_next()
        with self.assertRaises(CheckoutError):
            checkout(request(mug=1))
        self.assertIsNone(orders.find("o1"))

    def test_nothing_to_buy(self):
        with self.assertRaises(CheckoutError):
            checkout(request())
