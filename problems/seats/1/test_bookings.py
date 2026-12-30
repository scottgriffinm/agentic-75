import unittest

import shows
from bookings import BookingError, book


def request(*seats, id="b1", customer="ana"):
    return {"id": id, "customer": customer, "show": "s1", "seats": list(seats)}


class BookingTests(unittest.TestCase):
    def setUp(self):
        shows.clear()
        shows.create("s1", ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4"])

    def test_books_seats(self):
        book(request("A1", "A2"))
        self.assertEqual(shows.find("s1").booked, {"A1": "ana", "A2": "ana"})

    def test_booked_seat(self):
        book(request("A1"))
        with self.assertRaises(BookingError):
            book(request("A1", id="b2", customer="ben"))

    def test_unknown_seat(self):
        with self.assertRaises(BookingError):
            book(request("Z9"))
