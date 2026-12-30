from datetime import date

import clock

CODES = {
    "SPRING20": {"percent": 20, "last_day": date(2027, 3, 31)},
    "TENOFF": {"amount": 1000, "last_day": date(2027, 6, 30)},
}

_used = set()


class CodeError(Exception):
    pass


def discount(code, customer, total):
    """Return how many cents a code takes off."""
    code = tidy(code)
    rule = CODES.get(code)
    if rule is None:
        raise CodeError("no such code")
    if clock.today() > rule["last_day"]:
        raise CodeError("this code has ended")
    if (code, customer) in _used:
        raise CodeError("you already used this code")
    if "percent" in rule:
        return total * rule["percent"] // 100
    return min(rule["amount"], total)


def use(code, customer):
    """Remember that a customer has paid with a code."""
    _used.add((tidy(code), customer))


def tidy(code):
    return code.strip().upper()


def clear():
    _used.clear()
