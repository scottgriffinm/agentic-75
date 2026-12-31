import unittest

from dispatch import Dispatch


class DispatchTests(unittest.TestCase):
    def test_asks_the_closest_driver(self):
        dispatch = Dispatch()
        dispatch.online("Ana", (0, 0))
        dispatch.online("Ben", (5, 5))
        dispatch.order("o1", (4, 4), (9, 9))
        self.assertEqual(dispatch.offers(), {"Ben": "o1"})

    def test_an_accepted_order_is_not_offered_again(self):
        dispatch = Dispatch()
        dispatch.online("Ana", (0, 0))
        dispatch.order("o1", (4, 4), (9, 9))
        dispatch.offers()
        dispatch.accept("Ana")
        self.assertEqual(dispatch.offers(), {})
