import unittest

import store


class StoreTests(unittest.TestCase):
    def setUp(self):
        store.clear()

    def test_reads_what_was_written(self):
        self.assertTrue(store.write("a", [1], 0))
        self.assertEqual(store.read("a"), ([1], 1))

    def test_refuses_an_old_version(self):
        store.write("a", [1], 0)
        self.assertFalse(store.write("a", [2], 0))
