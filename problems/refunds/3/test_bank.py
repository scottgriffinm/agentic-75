import unittest

import bank


class BankTests(unittest.TestCase):
    def setUp(self):
        bank.clear()

    def test_send(self):
        bank.send("k1", "p1", 500)
        self.assertEqual(bank.paid("p1"), 500)

    def test_same_key_is_paid_once(self):
        bank.send("k1", "p1", 500)
        bank.send("k1", "p1", 500)
        self.assertEqual(bank.paid("p1"), 500)

    def test_declined(self):
        bank.next_result("declined")
        with self.assertRaises(bank.Declined):
            bank.send("k1", "p1", 500)
        self.assertEqual(bank.paid("p1"), 0)
