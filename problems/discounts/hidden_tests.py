from datetime import date


def buy(id="o1", customer="ana@example.com", code=None, **items):
    request = {"id": id, "customer": customer, "items": items}
    if code:
        request["code"] = code
    try:
        checkout.checkout(request)
        return True
    except Exception:
        return False


def give_back(id="o1", **items):
    try:
        returns.give_back(id, items)
        return True
    except Exception:
        return False


@check(1, "Customers without a code")
def pays_the_same_as_before():
    return buy(mug=2, poster=1) and payments.paid("o1") == 3490


@check(1, "Customers without a code")
def cannot_buy_less_than_one():
    return not buy(mug=2, shirt=-1) and not buy(id="o2", mug=0) and payments.paid("o1") == 0


@check(1, "The discount")
def percent_and_amount():
    return buy(code="SPRING20", shirt=1) and buy(id="o2", code="TENOFF", shirt=1) and (payments.paid("o1"), payments.paid("o2")) == (1920, 1400)


@check(1, "The discount")
def never_pays_the_customer():
    buy(code="TENOFF", poster=1)
    return payments.paid("o1") >= 0


@check(1, "Once for each customer")
def the_second_time_is_refused():
    return buy(code="SPRING20", mug=1) and not buy(id="o2", code="SPRING20", mug=1)


@check(1, "Once for each customer")
def the_same_email_typed_differently():
    return buy(code="SPRING20", mug=1) and not buy(id="o2", customer=" Ana@Example.com", code="SPRING20", mug=1)


@check(1, "Once for each customer")
def the_same_code_typed_differently():
    return buy(code="SPRING20", mug=1) and not buy(id="o2", code="spring20 ", mug=1)


@check(1, "Once for each customer")
def someone_else_can_use_it():
    return buy(code="SPRING20", mug=1) and buy(id="o2", customer="ben@example.com", code="SPRING20", mug=1)


@check(1, "Once for each customer")
def a_declined_card_does_not_use_it_up():
    payments.decline_next()
    return not buy(code="SPRING20", shirt=1) and buy(code="SPRING20", shirt=1) and payments.paid("o1") == 1920


@check(1, "The last day")
def works_on_the_last_day():
    clock.set_today(date(2027, 3, 31))
    return buy(code="SPRING20", shirt=1)


@check(1, "The last day")
def ends_the_day_after():
    clock.set_today(date(2027, 4, 1))
    return not buy(code="SPRING20", shirt=1) and payments.paid("o1") == 0


@check(2, "The amount")
def without_a_code():
    return buy(mug=2, shirt=1) and give_back(mug=1) and payments.paid("o1") == 3650


@check(2, "The amount")
def with_a_code():
    return buy(code="SPRING20", mug=2) and give_back(mug=1) and payments.paid("o1") == 1000


@check(2, "The amount")
def everything_at_once():
    return buy(code="TENOFF", mug=1, poster=1) and give_back(mug=1, poster=1) and payments.paid("o1") == 0


@check(2, "The amount")
def one_at_a_time():
    buy(code="TENOFF", mug=2, poster=1)
    return all([give_back(mug=1), give_back(poster=1), give_back(mug=1)]) and payments.paid("o1") == 0


@check(2, "Only what they bought")
def the_same_thing_twice():
    buy(mug=1, shirt=1)
    return give_back(mug=1) and not give_back(mug=1) and payments.paid("o1") == 2400


@check(2, "Only what they bought")
def something_else():
    buy(mug=1)
    return not give_back(shirt=1) and not give_back(mug=2) and payments.paid("o1") == 1250


@check(2, "Only what they bought")
def less_than_one():
    buy(mug=2)
    return not give_back(mug=-1) and payments.paid("o1") == 2500 and give_back(mug=2)
