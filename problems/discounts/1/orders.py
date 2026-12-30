"""In-memory store for orders."""
from copy import deepcopy

_orders = {}


def find(id):
    """Return a copy. Save it to keep changes."""
    return deepcopy(_orders.get(id))


def save(order):
    _orders[order["id"]] = deepcopy(order)


def clear():
    _orders.clear()
