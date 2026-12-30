import codes
import orders
import payments
from customers import account

PRICES = {"mug": 1250, "shirt": 2400, "poster": 990}


class CheckoutError(Exception):
    pass


def checkout(request):
    """Take payment and return the order.

    request = {
        "id": "o1",
        "customer": "ana@example.com",
        "items": {"mug": 2, "poster": 1},
        "code": "SPRING20",  # optional
    }
    """
    items = request["items"]
    if not items or any(item not in PRICES for item in items):
        raise CheckoutError("nothing to buy")
    total = sum(PRICES[item] * count for item, count in items.items())
    if request.get("code"):
        try:
            total -= codes.redeem(request["code"], request["customer"], total)
        except codes.CodeError as error:
            raise CheckoutError(str(error))
    try:
        payments.charge(request["id"], total)
    except payments.Declined:
        raise CheckoutError("card declined")
    order = {"id": request["id"], "customer": account(request["customer"]), "items": items, "paid": total}
    orders.save(order)
    return order
