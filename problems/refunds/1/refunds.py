from payments import find, save


class RefundError(Exception):
    pass


def refund(request):
    """Handle one refund request from a merchant's server.

    request = {
        "id": "r1",          # each merchant numbers its own requests
        "merchant": "acme",
        "payment": "p1",
    }
    """
    payment = find(request["payment"])
    if payment is None or payment.merchant != request["merchant"]:
        raise RefundError("payment not found")
    payment.refunded += payment.total
    save(payment)
    return payment
