import unittest

import payments
from refunds import RefundError, refund


def request(id="r1", merchant="acme", payment="p1", **extra):
    return {"id": id, "merchant": merchant, "payment": payment, **extra}


class RefundTests(unittest.TestCase):
    def setUp(self):
        payments.clear()
        payments.create("p1", "acme", 5000)

    def test_full_refund(self):
        self.assertEqual(refund(request()).refunded, 5000)

    def test_saves_payment(self):
        refund(request())
        self.assertEqual(payments.find("p1").refunded, 5000)

    def test_wrong_merchant(self):
        with self.assertRaises(RefundError):
            refund(request(merchant="other"))

    def test_unknown_payment(self):
        with self.assertRaises(RefundError):
            refund(request(payment="missing"))
