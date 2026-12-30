def send(id, amount=None, merchant="acme", payment="p1"):
    request = {"id": id, "merchant": merchant, "payment": payment}
    if amount is not None:
        request["amount"] = amount
    return refunds.refund(request)


def total(payment="p1"):
    return payments.find(payment).refunded


def rejected(*args, **kwargs):
    before = total()
    try:
        send(*args, **kwargs)
    except refunds.RefundError:
        return total() == before
    return False


@check(1, "Full refunds")
def full():
    return send("a").refunded == 5000 and total() == 5000


@check(1, "Full refunds")
def only_once():
    send("a")
    return rejected("b")


@check(1, "Full refunds")
def other_merchant():
    return rejected("a", merchant="other")


@check(1, "Repeated requests")
def repeat_gets_same_answer():
    send("a")
    return send("a").refunded == 5000 and total() == 5000


@check(1, "Repeated requests")
def merchants_number_their_own_requests():
    send("a")
    send("a", merchant="other", payment="p2")
    return total() == 5000 and total("p2") == 5000


@check(2, "Partial refunds")
def parts_add_up():
    send("a", 2000)
    send("b", 1500)
    return total() == 3500


@check(2, "Partial refunds")
def rest_after_part():
    send("a", 2000)
    send("b")
    return total() == 5000


@check(2, "Partial refunds")
def equal_amounts_are_separate():
    send("a", 1000)
    send("b", 1000)
    return total() == 2000


@check(2, "Refund limits")
def over_what_is_left():
    send("a", 2000)
    return rejected("b", 3001) and rejected("c", 5000)


@check(2, "Refund limits")
def zero_and_negative():
    return rejected("a", 0) and rejected("b", -500)


@check(2, "Repeated requests")
def repeated_part():
    send("a", 2000)
    send("a", 2000)
    return total() == 2000


@check(3, "Bank payments")
def sends_the_money():
    send("a", 2000)
    send("b")
    return bank.paid("p1") == 5000


@check(3, "Bank payments")
def equal_amounts_are_both_sent():
    send("a", 1000)
    send("b", 1000)
    return bank.paid("p1") == 2000


@check(3, "Bank payments")
def merchants_do_not_share_keys():
    send("a", 1000)
    send("a", 700, merchant="other", payment="p2")
    return bank.paid("p1") == 1000 and bank.paid("p2") == 700


@check(3, "Bank failures")
def declined_can_be_refunded_later():
    bank.next_result("declined")
    return rejected("a", 4000) and send("b") and bank.paid("p1") == total() == 5000


@check(3, "Bank failures")
def timeout_after_sending():
    bank.next_result("timeout, sent")
    failed = refused("a", 2000)
    send("a", 2000)
    return failed and bank.paid("p1") == total() == 2000


@check(3, "Bank failures")
def timeout_before_sending():
    bank.next_result("timeout, not sent")
    failed = refused("a", 2000)
    send("a", 2000)
    return failed and bank.paid("p1") == total() == 2000


@check(3, "Bank failures")
def unknown_money_is_not_given_away():
    bank.next_result("timeout, sent")
    return refused("a", 4000) and refused("b", 2000) and bank.paid("p1") == 4000


@check(3, "Bank failures")
def full_refund_after_timeout():
    bank.next_result("timeout, sent")
    failed = refused("a")
    send("a")
    return failed and bank.paid("p1") == total() == 5000


def refused(*args):
    try:
        send(*args)
    except refunds.RefundError:
        return True
    return False


def setup():
    payments.create("p1", "acme", 5000)
    payments.create("p2", "other", 5000)
