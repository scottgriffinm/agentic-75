CARD, OTHER = "4000 1234 5678 9010", "5100 0000 0000 0008"
MINUTE, NOON = 60, 43200
count = 0


def pay(amount=2500, at=0, card=CARD, id=None, country="NO"):
    """Send a payment, with its time in minutes after noon."""
    global count
    count += 1
    return rules.decide({"id": id or f"payment {count}", "card": card, "amount": amount, "country": country, "home": "NO", "time": NOON + at * MINUTE})


def report(since, card=CARD):
    return list(rules.report(card, NOON + since * MINUTE))


@check(1, "Stolen cards")
def blocks_small_payments_too():
    stolen.add("4000123456789010")
    return pay(300, card="4000123456789010") == "block"


@check(1, "Stolen cards")
def card_numbers_with_spaces_or_dashes():
    stolen.add("4000123456789010")
    return all(pay(card=card) == "block" for card in [CARD, CARD.replace(" ", "-"), CARD.replace(" ", "")])


@check(1, "Stolen cards")
def other_cards_still_work():
    stolen.add("4000123456789010")
    return pay(card=OTHER) == "approve"


@check(1, "Other rules")
def small_payments_from_another_country():
    return pay(999, country="FR") == "approve" and pay(1000, country="FR") == "review"


@check(1, "Other rules")
def large_payments():
    return pay(100000) == "approve" and pay(100001) == "review"


@check(2, "Testing a card")
def the_fourth_payment_in_ten_minutes():
    return [pay(100, at) for at in [0, 1, 2, 3]] == ["approve"] * 3 + ["review"]


@check(2, "Testing a card")
def payments_further_apart_are_fine():
    return all(pay(100, at) == "approve" for at in range(0, 60, 4))


@check(2, "Testing a card")
def the_same_card_written_in_another_way():
    pay(100, 0), pay(100, 1, CARD.replace(" ", "-")), pay(100, 2, CARD.replace(" ", ""))
    return pay(100, 3) == "review" and pay(100, 3, OTHER) == "approve"


@check(2, "Testing a card")
def goes_by_the_time_in_the_payment():
    pay(100, 60), pay(100, 61), pay(100, 62)
    return pay(100, 0) == "approve" and pay(100, 63) == "review"


@check(2, "Testing a card")
def stolen_cards_are_still_blocked():
    pay(100, 0), pay(100, 1), pay(100, 2)
    stolen.add("4000123456789010")
    return pay(100, 3) == "block"


@check(2, "Sent again")
def the_same_payment_counts_once():
    for _ in range(5):
        pay(100, 0, id="a")
    return pay(100, 1) == "approve"


@check(2, "Sent again")
def the_same_payment_gets_the_same_answer():
    first = [pay(100, at, id=f"p{at}") for at in range(5)]
    return first == [pay(100, at, id=f"p{at}") for at in range(5)] == ["approve"] * 3 + ["review"] * 2


@check(3, "Paying back")
def returns_what_the_thief_paid():
    pay(at=0, id="mine"), pay(at=60, id="first"), pay(at=120, id="second"), pay(at=120, id="other", card=OTHER)
    return report(30) == ["first", "second"]


@check(3, "Paying back")
def oldest_first_even_when_they_arrive_late():
    pay(at=120, id="second"), pay(at=60, id="first")
    return report(60) == ["first", "second"]


@check(3, "Paying back")
def an_earlier_time_pays_back_only_the_rest():
    pay(at=0, id="a"), pay(at=60, id="b"), pay(at=120, id="c")
    return report(90) == ["c"] and report(30) == ["b"] and report(30) == []


@check(3, "Paying back")
def a_later_time_does_not_free_the_thief():
    report(0)
    report(60)
    return pay(at=30) == "block"


@check(3, "After the report")
def new_payments_are_blocked():
    report(0)
    return pay(100, 5, CARD.replace(" ", "-")) == "block" and pay(100, 0) == "block" and pay(at=5, card=OTHER) == "approve"


@check(3, "After the report")
def late_payments_of_the_owner_are_fine():
    report(60)
    return pay(at=30) == "approve" and pay(at=61) == "block"


@check(3, "After the report")
def payments_in_review_are_blocked():
    pay(country="FR", at=0, id="owner"), pay(country="FR", at=60, id="thief")
    paid_back = report(30)
    return paid_back == [] and pay(country="FR", at=60, id="thief") == "block" and pay(country="FR", at=0, id="owner") == "review"


@check(3, "After the report")
def approved_payments_keep_their_answer():
    pay(at=60, id="a")
    report(0)
    return pay(at=60, id="a") == "approve" and report(0) == []
