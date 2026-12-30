import unittest

import people
from suggest import suggestions


class SuggestionTests(unittest.TestCase):
    def setUp(self):
        people.clear()
        for name in ["ana", "ben", "cem", "dia", "eva"]:
            people.add(name)

    def test_suggests_a_friend_of_a_friend(self):
        people.connect("ana", "ben")
        people.connect("ben", "dia")
        self.assertEqual(suggestions("ana"), ["dia"])

    def test_most_friends_in_common_come_first(self):
        for a, b in [("ana", "ben"), ("ana", "cem"), ("ben", "eva"), ("ben", "dia"), ("cem", "dia")]:
            people.connect(a, b)
        self.assertEqual(suggestions("ana"), ["dia", "eva"])

    def test_nobody_to_suggest(self):
        self.assertEqual(suggestions("ana"), [])
