import unittest

import model
from agent import Agent


class AgentTests(unittest.TestCase):
    def test_answers(self):
        model.will_say({"text": "Hi!"})
        self.assertEqual(Agent().ask("Hello"), "Hi!")

    def test_uses_a_tool(self):
        model.will_say({"use": "find_order", "with": {"order": "7"}}, {"text": "We sent it on Monday."})
        self.assertEqual(Agent().ask("Where's order 7?"), "We sent it on Monday.")
