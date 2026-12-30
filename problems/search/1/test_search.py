import unittest

import catalog
from search import search


class SearchTests(unittest.TestCase):
    def setUp(self):
        catalog.clear()
        catalog.add("p1", "Running shoes", "Light and fast.")
        catalog.add("p2", "Wool socks", "Warm in winter.")

    def test_finds_a_product_by_name(self):
        self.assertEqual(search("shoes"), ["p1"])

    def test_finds_a_product_by_description(self):
        self.assertEqual(search("winter"), ["p2"])

    def test_capital_letters_do_not_matter(self):
        self.assertEqual(search("SOCKS"), ["p2"])

    def test_finds_nothing(self):
        self.assertEqual(search("lamp"), [])
