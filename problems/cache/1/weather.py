"""A stand-in for the weather service. Every request costs money."""

asked = []
_down = False


class Unavailable(Exception):
    """The service didn't answer."""


def fetch(city):
    """Ask for the latest forecast, such as {"city": "Paris", "high": 21}."""
    asked.append(city)
    if _down:
        raise Unavailable()
    return {"city": city, "high": 20 + len(asked)}


def go_down():
    """For tests: stop answering."""
    global _down
    _down = True


def come_back():
    """For tests: answer again."""
    global _down
    _down = False


def clear():
    asked.clear()
    come_back()
