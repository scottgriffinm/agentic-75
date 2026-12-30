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
    if not items or any(item not in PRICES or count < 1 for item, count in items.items()):
        raise CheckoutError("nothing to buy")
    customer = account(request["customer"])
    total = sum(PRICES[item] * count for item, count in items.items())
    if request.get("code"):
        try:
            total -= codes.discount(request["code"], customer, total)
        except codes.CodeError as error:
            raise CheckoutError(str(error))
    try:
        payments.charge(request["id"], total)
    except payments.Declined:
        raise CheckoutError("card declined")
    if request.get("code"):
        codes.use(request["code"], customer)
    order = {"id": request["id"], "customer": customer, "items": items, "paid": total}
    orders.save(order)
    return order
