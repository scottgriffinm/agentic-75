import unittest

from words import best


class WordTests(unittest.TestCase):
    def test_words_that_share_a_letter(self):
        self.assertEqual(best(["tea", "cake"]), ["cake"])

    def test_words_that_fit_together(self):
        self.assertEqual(sorted(best(["pie", "sun", "nuts"])), ["nuts", "pie"])
