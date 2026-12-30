import unittest
from datetime import date

import clock
import codes
import orders
import payments
from checkout import CheckoutError, checkout


def request(code, id="o1", customer="ana@example.com", **items):
    return {"id": id, "customer": customer, "items": items, "code": code}


class CodeTests(unittest.TestCase):
    def setUp(self):
        clock.set_today(date(2027, 3, 10))
        codes.clear()
        orders.clear()
        payments.clear()

    def test_percent_off(self):
        checkout(request("SPRING20", shirt=1))
        self.assertEqual(payments.paid("o1"), 1920)

    def test_amount_off(self):
        checkout(request("TENOFF", shirt=1))
        self.assertEqual(payments.paid("o1"), 1400)

    def test_small_letters(self):
        checkout(request("spring20", shirt=1))
        self.assertEqual(payments.paid("o1"), 1920)

    def test_code_ends_after_its_last_day(self):
        clock.set_today(date(2027, 3, 31))
        checkout(request("SPRING20", shirt=1))
        clock.set_today(date(2027, 4, 1))
        with self.assertRaises(CheckoutError):
            checkout(request("SPRING20", id="o2", customer="ben@example.com", shirt=1))

    def test_code_works_once_for_each_customer(self):
        checkout(request("SPRING20", shirt=1))
        with self.assertRaises(CheckoutError):
            checkout(request("SPRING20", id="o2", shirt=1))
        checkout(request("SPRING20", id="o3", customer="ben@example.com", shirt=1))

    def test_unknown_code(self):
        with self.assertRaises(CheckoutError):
            checkout(request("SPRING99", shirt=1))
