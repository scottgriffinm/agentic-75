import bank
from payments import find, save


class RefundError(Exception):
    pass


def refund(request):
    payment = find(request["payment"])
    if payment is None or payment.merchant != request["merchant"]:
        raise RefundError("payment not found")

    id = request["id"]
    entry = payment.requests.get(id)
    if entry is None:
        left = payment.total - sum(e["amount"] for e in payment.requests.values())
        amount = request.get("amount")
        if amount is None:
            amount = left
        if not 0 < amount <= left:
            raise RefundError("invalid amount")
        entry = payment.requests[id] = {"amount": amount, "done": False}
        save(payment)
    if entry["done"]:
        return payment

    try:
        bank.send((payment.merchant, id), payment.id, entry["amount"])
    except bank.Declined:
        del payment.requests[id]
        save(payment)
        raise RefundError("declined by the bank")
    except bank.Timeout:
        raise RefundError("the bank didn't answer")
    entry["done"] = True
    payment.refunded += entry["amount"]
    save(payment)
    return payment
