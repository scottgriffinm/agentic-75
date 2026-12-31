import json

import model
from refunds import refund
from tools import TOOLS

STEPS = 10
ASK_FIRST = {"refund": refund}
EVERYTHING = {**TOOLS, **ASK_FIRST}
DESCRIPTIONS = {name: tool.__doc__.splitlines()[0] for name, tool in EVERYTHING.items()}
SORRY = "Sorry, I couldn't work this out. A colleague will get back to you."
SPACE = 3500
LONGEST = 1200


class Agent:
    """Talks to one customer."""

    def __init__(self):
        self.messages = []
        self.waiting = None

    def ask(self, text):
        """Return the agent's answer to what the customer wrote."""
        self.settle(False)
        self.messages.append({"from": "customer", "text": text})
        return self.work()

    def confirm(self, yes):
        """The customer pressed yes or no. Only this can start something from ASK_FIRST."""
        if not self.waiting:
            raise ValueError("There is nothing to confirm")
        self.settle(yes)
        return self.work()

    def settle(self, yes):
        """Do what we were waiting for, or tell the model that the customer said no."""
        if self.waiting:
            wanted, self.waiting = self.waiting, None
            self.tell(self.use(wanted) if yes else "The customer didn't agree, so this was not done.")

    def work(self):
        for _ in range(STEPS):
            answer = model.reply(shorten(self.messages), DESCRIPTIONS)
            self.messages.append(answer)
            if "use" not in answer:
                return answer["text"]
            if answer["use"] in ASK_FIRST:
                self.waiting = answer
                details = ", ".join(f"{name} {value}" for name, value in answer["with"].items())
                return f"Do you agree to this {answer['use']}: {details}?"
            self.tell(self.use(answer))
        self.messages.append({"from": "model", "text": SORRY})
        return SORRY

    def use(self, wanted):
        """Run a tool. When that fails, the model gets to know why, so it can try something else."""
        try:
            return str(EVERYTHING[wanted["use"]](**wanted["with"]))
        except Exception as problem:
            return f"That didn't work. {type(problem).__name__}: {problem}"

    def tell(self, text):
        self.messages.append({"from": "tool", "text": text})


def shorten(messages):
    """Keep the customer's first and latest message, and as many of the last ones as the model can read."""
    messages = [cut(message) for message in messages]
    latest = max(place for place, message in enumerate(messages) if message["from"] == "customer")
    start = len(messages)
    while start and len(json.dumps(pick(messages, latest, start - 1))) <= SPACE:
        start -= 1
    while start < len(messages) and messages[start]["from"] == "tool":
        start += 1
    return pick(messages, latest, start)


def pick(messages, latest, start):
    return [message for place, message in enumerate(messages) if place in (0, latest) or place >= start]


def cut(message):
    text = message.get("text", "")
    if len(json.dumps(text)) <= LONGEST:
        return message
    while len(json.dumps(text)) > LONGEST:
        text = text[:len(text) * 3 // 4]
    return {**message, "text": text + " (cut off)"}
