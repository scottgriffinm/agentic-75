"""In-memory payment store. Amounts are whole cents."""
from copy import deepcopy

_payments = {}


class Payment:
    def __init__(self, id, merchant, total):
        self.id = id
        self.merchant = merchant
        self.total = total
        self.refunded = 0
        self.requests = {}


def create(id, merchant, total):
    save(Payment(id, merchant, total))


def find(id):
    """Return a copy. Call save() to keep changes."""
    return deepcopy(_payments.get(id))


def save(payment):
    _payments[payment.id] = deepcopy(payment)


def clear():
    _payments.clear()
