"""A stand-in for the payment company. Amounts are whole cents."""

_charges = {}
_next = []
_during = []


class Declined(Exception):
    """The card was refused. No money was taken."""


class Timeout(Exception):
    """The company didn't answer. The money may or may not have been taken."""


def charge(key, customer, amount):
    """Take money from the customer. This can take many minutes.

    The company remembers every key it has charged and never charges the same key twice.
    """
    if _during:
        _during.pop(0)()
    result = _next.pop(0) if _next else "ok"
    if result == "declined":
        raise Declined()
    if result != "timeout, not taken" and key not in _charges:
        _charges[key] = (customer, amount)
    if result.startswith("timeout"):
        raise Timeout()


def refund(key):
    """Give back the money for a key. Does nothing if it was never charged."""
    _charges.pop(key, None)


def paid(customer):
    return sum(amount for name, amount in _charges.values() if name == customer)


def next_result(result):
    """For tests: "declined", "timeout, taken" or "timeout, not taken"."""
    _next.append(result)


def during_next_charge(action):
    """For tests: run something while the company is working."""
    _during.append(action)


def clear():
    _charges.clear()
    _next.clear()
    _during.clear()
