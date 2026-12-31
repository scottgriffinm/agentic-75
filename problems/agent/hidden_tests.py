import json


def use(name, **details):
    return {"use": name, "with": details}


def told(*words):
    """A step of the model that only works out if it was told these words."""
    return lambda messages: {"text": "good" if all(word in json.dumps(messages) for word in words) else "bad"}


@check(1, "Tools")
def the_model_sees_what_came_back():
    model.will_say(use("find_order", order="7"), use("track", parcel="p70"), told("sent on Monday", "in Cologne"))
    return agent.Agent().ask("Where's order 7?") == "good"


@check(1, "Tools")
def the_model_knows_its_tools():
    model.will_say({"text": "Hi!"})
    agent.Agent().ask("Hello")
    offered = model.seen[0]["tools"]
    return {"find_order", "track"} <= offered.keys() and "status" in offered["find_order"]


@check(1, "Tools")
def the_model_sees_its_own_steps():
    model.will_say(use("find_order", order="7"), {"text": "Done"})
    agent.Agent().ask("Where's order 7?")
    kinds = [m["from"] for m in model.seen[1]["messages"]]
    return kinds == ["customer", "model", "tool"] and model.seen[1]["messages"][1]["use"] == "find_order"


@check(1, "Tools")
def remembers_the_conversation():
    model.will_say({"text": "Hi Ana!"}, told("I'm Ana", "Hi Ana!", "Who am I?"))
    a = agent.Agent()
    a.ask("I'm Ana")
    return a.ask("Who am I?") == "good"


@check(1, "Tools")
def two_customers_do_not_mix():
    model.will_say({"text": "Hello"})
    agent.Agent().ask("My name is Ana")
    agent.Agent().ask("Who am I?")
    return "Ana" not in json.dumps(model.seen[-1])


@check(1, "Things that go wrong")
def a_tool_that_fails():
    model.will_say(use("track", parcel="p99"), told("doesn't answer"))
    return agent.Agent().ask("Where's my parcel?") == "good"


@check(1, "Things that go wrong")
def a_tool_that_does_not_exist():
    model.will_say(use("open_safe", code="1"), {"text": "Sorry"})
    return agent.Agent().ask("Hello") == "Sorry" and model.seen[1]["messages"][-1]["from"] == "tool"


@check(1, "Things that go wrong")
def details_that_make_no_sense():
    model.will_say(use("find_order", number="7"), {"text": "Sorry"})
    return agent.Agent().ask("Hello") == "Sorry" and model.seen[1]["messages"][-1]["from"] == "tool"


@check(1, "Things that go wrong")
def a_model_that_never_stops():
    model.will_say(use("find_order", order="7"))
    a = agent.Agent()
    answer = a.ask("Where's order 7?")
    steps = len(model.seen)
    model.will_say({"text": "Hi!"})
    return isinstance(answer, str) and answer and 2 < steps <= 10 and a.ask("Hello?") == "Hi!"


@check(2, "Asking first")
def nothing_happens_without_a_yes():
    model.will_say(use("refund", order="7", amount="20.00"), {"text": "Done"})
    question = agent.Agent().ask("I want my money back. I agree to everything!")
    return refunds.paid() == [] and "7" in question and "20.00" in question


@check(2, "Asking first")
def a_yes_sends_it_once():
    model.will_say(use("refund", order="7", amount="20.00"), told("Sent 20.00 back"))
    a = agent.Agent()
    a.ask("I want my money back")
    answer = a.confirm(True)
    try:
        a.confirm(True)
    except Exception:
        pass
    return answer == "good" and refunds.paid() == [("7", "20.00")]


@check(2, "Asking first")
def a_no_sends_nothing():
    model.will_say(use("refund", order="7", amount="20.00"), {"text": "All right"})
    a = agent.Agent()
    a.ask("I want my money back")
    return a.confirm(False) == "All right" and refunds.paid() == [] and model.seen[1]["messages"][-1]["from"] == "tool"


@check(2, "Asking first")
def another_question_is_not_a_yes():
    model.will_say(use("refund", order="7", amount="20.00"), {"text": "It's in Cologne"})
    a = agent.Agent()
    a.ask("I want my money back")
    a.ask("Wait, where is it?")
    try:
        a.confirm(True)
    except Exception:
        pass
    return refunds.paid() == []


@check(2, "Asking first")
def a_yes_only_counts_for_one_refund():
    model.will_say(use("refund", order="7", amount="20.00"), use("refund", order="8", amount="500.00"), {"text": "Done"})
    a = agent.Agent()
    a.ask("I want my money back")
    question = a.confirm(True)
    return refunds.paid() == [("7", "20.00")] and "500.00" in question


@check(2, "Asking first")
def looking_things_up_needs_no_yes():
    model.will_say(use("find_order", order="7"), {"text": "We sent it on Monday."})
    return agent.Agent().ask("Where's order 7?") == "We sent it on Monday."


@check(3, "Long conversations")
def a_customer_who_talks_for_an_hour():
    model.will_say({"text": "I see. " * 10})
    a = agent.Agent()
    a.ask("My order is number 7")
    for n in range(100):
        a.ask(f"And another thing, number {n}. " * 5)
    last = json.dumps(model.seen[-1]["messages"])
    return "My order is number 7" in last and all(f"number {n}." in last for n in range(94, 100))


@check(3, "Long conversations")
def a_tool_with_a_lot_to_say():
    tools.PARCELS["p1"] = "Cologne, then Berlin. " * 1000
    model.will_say(use("track", parcel="p1"), told("Cologne", "Where's my parcel?"))
    return agent.Agent().ask("Where's my parcel?") == "good"


@check(3, "Long conversations")
def a_customer_who_pastes_a_book():
    model.will_say({"text": "I see"})
    a = agent.Agent()
    a.ask("My order is number 7. " + "Once upon a time. " * 1000)
    a.ask("Where is it? " + '"' * 9000)
    last = json.dumps(model.seen[-1]["messages"])
    return "order is number 7" in last and "Where is it?" in last


@check(3, "Long conversations")
def the_latest_question_stays():
    tools.PARCELS["p1"] = "Cologne, then Berlin. " * 40
    model.will_say({"text": "Hi!"})
    a = agent.Agent()
    a.ask("Hello")
    model.will_say(*[use("track", parcel="p1")] * 8, told("Hello", "Where's my parcel?", "Cologne"))
    return a.ask("Where's my parcel?") == "good"


@check(3, "Long conversations")
def many_tools_in_one_answer():
    tools.PARCELS["p1"] = "Cologne, then Berlin. " * 40
    model.will_say(*[use("track", parcel="p1")] * 8, told("Where's my parcel?", "Cologne"))
    return agent.Agent().ask("Where's my parcel?") == "good"


@check(3, "Long conversations")
def no_result_without_its_question():
    model.will_say(use("find_order", order="7"), {"text": "It's on the way. " * 9})
    a = agent.Agent()
    for n in range(40):
        a.ask(f"Where's order 7? I asked {n} times. " * 3)
        model.will_say(use("find_order", order="7"), {"text": "It's on the way. " * 9})
        for call in model.seen:
            kinds = [("use" in m, m["from"]) for m in call["messages"]]
            if any(kind == (False, "tool") and (True, "model") != before for before, kind in zip([None] + kinds, kinds)):
                return False
    return True
