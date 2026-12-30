import unittest

import payments


class PaymentTests(unittest.TestCase):
    def setUp(self):
        payments.clear()

    def test_charge(self):
        payments.charge("k1", "ana", 1200)
        self.assertEqual(payments.paid("ana"), 1200)

    def test_same_key_is_charged_once(self):
        payments.charge("k1", "ana", 1200)
        payments.charge("k1", "ana", 1200)
        self.assertEqual(payments.paid("ana"), 1200)

    def test_refund(self):
        payments.charge("k1", "ana", 1200)
        payments.refund("k1")
        self.assertEqual(payments.paid("ana"), 0)
