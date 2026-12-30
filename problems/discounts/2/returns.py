import orders
import payments
from checkout import PRICES


class ReturnError(Exception):
    pass


def give_back(order_id, items):
    """Refund the things a customer sends back, and return the amount.

    items = {"mug": 1}
    """
    order = orders.find(order_id)
    if order is None:
        raise ReturnError("no such order")
    for item, count in items.items():
        if order["items"].get(item, 0) < count:
            raise ReturnError(f"this order doesn't have {count} of {item}")
    amount = sum(PRICES[item] * count for item, count in items.items())
    payments.refund(order_id, amount)
    return amount
