from datetime import date

import clock

CODES = {
    "SPRING20": {"percent": 20, "last_day": date(2027, 3, 31)},
    "TENOFF": {"amount": 1000, "last_day": date(2027, 6, 30)},
}

_used = set()


class CodeError(Exception):
    pass


def redeem(code, customer, total):
    """Use a code and return how many cents it takes off."""
    rule = CODES.get(code.strip().upper())
    if rule is None:
        raise CodeError("no such code")
    if clock.today() >= rule["last_day"]:
        raise CodeError("this code has ended")
    if (code, customer) in _used:
        raise CodeError("you already used this code")
    _used.add((code, customer))
    if "percent" in rule:
        return total * rule["percent"] // 100
    return rule["amount"]


def clear():
    _used.clear()
