"""A stand-in for the bank. Amounts are whole cents."""

_paid = {}
_next = []


class Declined(Exception):
    """The bank refused. No money was sent."""


class Timeout(Exception):
    """The bank didn't answer. The money may or may not have been sent."""


def send(key, payment_id, amount):
    """Send money back to the customer.

    The bank remembers every key it has paid and never pays the same key twice.
    """
    result = _next.pop(0) if _next else "ok"
    if result == "declined":
        raise Declined()
    if result != "timeout, not sent" and key not in _paid:
        _paid[key] = (payment_id, amount)
    if result.startswith("timeout"):
        raise Timeout()


def paid(payment_id):
    return sum(amount for id, amount in _paid.values() if id == payment_id)


def next_result(result):
    """For tests: "declined", "timeout, sent" or "timeout, not sent"."""
    _next.append(result)


def clear():
    _paid.clear()
    _next.clear()
