import orders
import payments
from checkout import PRICES


class ReturnError(Exception):
    pass


def worth(items):
    return sum(PRICES[item] * count for item, count in items.items())


def give_back(order_id, items):
    """Refund the things a customer sends back, and return the amount.

    items = {"mug": 1}
    """
    order = orders.find(order_id)
    if order is None:
        raise ReturnError("no such order")
    returned = order.setdefault("returned", {})
    for item, count in items.items():
        if count < 1 or returned.get(item, 0) + count > order["items"].get(item, 0):
            raise ReturnError(f"this order doesn't have {count} of {item} left to return")
        returned[item] = returned.get(item, 0) + count
    owed = order["paid"] * worth(returned) // worth(order["items"])
    amount = owed - order.get("refunded", 0)
    order["refunded"] = owed
    orders.save(order)
    payments.refund(order_id, amount)
    return amount
