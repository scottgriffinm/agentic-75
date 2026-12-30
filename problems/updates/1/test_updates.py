import unittest

import clock
import database
import shops
from updates import accept, work


def update(id, shop="bikes", order="o1", status="shipped"):
    return {"id": id, "shop": shop, "order": order, "status": status}


def run(seconds):
    """Let one machine work for a while."""
    end = clock.now() + seconds
    while clock.now() < end:
        before = clock.now()
        work()
        if clock.now() == before:
            clock.advance(1)


class UpdateTests(unittest.TestCase):
    def setUp(self):
        database.clear()
        shops.clear()

    def test_sends_an_update(self):
        accept(update("u1"))
        run(60)
        self.assertEqual(shops.received("bikes"), ["u1"])

    def test_tries_again(self):
        shops.go_down("bikes", 60)
        accept(update("u1"))
        run(3600)
        self.assertEqual(shops.received("bikes"), ["u1"])
