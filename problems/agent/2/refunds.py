"""Sends money back to customers. This can't be undone."""

_paid = []


def refund(order, amount):
    """Send money back for an order. The amount is in dollars, such as "20.00"."""
    if order not in ("7", "8"):
        raise LookupError(f"There is no order {order}")
    _paid.append((order, amount))
    return f"Sent {amount} back for order {order}"


def paid():
    return list(_paid)
