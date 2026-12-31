"""A stand-in for an AI model, so you can work without an account or a key."""

import json

LIMIT = 4000
seen = []
_script = []


class TooLong(Exception):
    pass


def reply(messages, tools):
    """Ask the model what to do next.

    messages is everything so far, oldest first:
        {"from": "customer", "text": "Where's order 7?"}
        {"from": "model", "use": "find_order", "with": {"order": "7"}}
        {"from": "tool", "text": "It was sent on Monday."}
        {"from": "model", "text": "We sent it on Monday."}
    tools is what the model can use, such as {"find_order": "Look up an order."}

    It answers with one message from the model, which has either "text" or "use" and "with".
    """
    if len(json.dumps(messages)) > LIMIT:
        raise TooLong("The model can only read 4,000 characters")
    seen.append({"messages": [dict(m) for m in messages], "tools": dict(tools)})
    step = _script.pop(0) if len(_script) > 1 else _script[0]
    return {"from": "model", **(step(messages) if callable(step) else step)}


def will_say(*steps):
    """For tests: what the model answers, one after the other. The last one is repeated."""
    seen.clear()
    _script[:] = steps
