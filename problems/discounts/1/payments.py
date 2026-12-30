"""A stand-in for the payment company. Amounts are whole cents."""

_paid = {}
_decline = []


class Declined(Exception):
    """The card was refused. No money was taken."""


def charge(order, amount):
    """Take money from the customer. A negative amount sends money to the customer."""
    if _decline:
        _decline.pop()
        raise Declined()
    _paid[order] = _paid.get(order, 0) + amount


def refund(order, amount):
    """Send money back to the customer."""
    _paid[order] = _paid.get(order, 0) - amount


def paid(order):
    """What the customer has paid for an order, after refunds."""
    return _paid.get(order, 0)


def decline_next():
    """For tests: refuse the next card."""
    _decline.append(True)


def clear():
    _paid.clear()
    _decline.clear()
