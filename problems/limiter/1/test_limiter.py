import unittest

import clock
import limiter


class LimiterTests(unittest.TestCase):
    def setUp(self):
        limiter.clear()

    def test_ten_requests_are_allowed(self):
        self.assertTrue(all(limiter.allow("ana") for _ in range(10)))

    def test_the_next_one_is_refused(self):
        for _ in range(10):
            limiter.allow("ana")
        self.assertFalse(limiter.allow("ana"))

    def test_allowed_again_later(self):
        for _ in range(11):
            limiter.allow("ana")
        clock.advance(61)
        self.assertTrue(limiter.allow("ana"))
