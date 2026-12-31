import unittest

import documents
import people
import store


class DocumentTests(unittest.TestCase):
    def setUp(self):
        people.clear()
        store.clear()
        people.join("ana", "design")
        people.join("ben", "design")
        people.join("cem", "sales")

    def test_the_owner_can_read(self):
        id = documents.create("ana", "Plan", "Secret")
        self.assertEqual(documents.read("ana", id)["text"], "Secret")

    def test_the_team_can_read_team_documents(self):
        id = documents.create("ana", "Plan", "Ours", for_team=True)
        self.assertEqual(documents.read("ben", id)["text"], "Ours")

    def test_the_home_page_only_shows_yours(self):
        documents.create("ana", "Plan")
        self.assertEqual(documents.home("ana"), ["Plan"])
        self.assertEqual(documents.home("cem"), [])

    def test_search(self):
        documents.create("ana", "Plan")
        self.assertEqual(documents.search("ana", "plan"), {"count": 1, "titles": ["Plan"]})
