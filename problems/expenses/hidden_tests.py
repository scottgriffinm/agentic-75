def spent(by, amount, *people, **more):
    return {"paid_by": by, "amount": amount, "for": list(people), **more}


def owes(*items):
    """Balances without the people at zero."""
    return {person: cents for person, cents in expenses.balances(list(items)).items() if cents}


TRIP = [
    ("ana", 1000, "ana", "ben", "cem"), ("ben", 4999, "ana", "ben", "cem", "dia"),
    ("eva", 701, "ana", "dia"), ("cem", 12345, "ben", "cem", "dia", "eva", "ana"), ("dia", 1, "ana", "ben"),
]


def trip():
    return [spent(*item) for item in TRIP]


def settled(items):
    """Check the payments and return them."""
    left, payments = dict(expenses.balances(items)), [tuple(p) for p in expenses.settle(items)]
    for sender, receiver, cents in payments:
        assert cents > 0 and sender != receiver
        left[sender] += cents
        left[receiver] -= cents
    assert not any(left.values())
    return payments


@check(1, "Shares")
def cents_that_are_left_over_go_to_the_first_people():
    return owes(spent("ana", 1000, "ana", "ben", "cem")) == {"ana": 666, "ben": -333, "cem": -333}


@check(1, "Shares")
def two_cents_left_over():
    return owes(spent("dia", 1001, "ana", "ben", "cem")) == {"dia": 1001, "ana": -334, "ben": -334, "cem": -333}


@check(1, "Shares")
def the_payer_does_not_take_part():
    return owes(spent("ana", 1000, "ben")) == {"ana": 1000, "ben": -1000}


@check(1, "Balances")
def everything_adds_up_to_zero():
    return sum(expenses.balances(trip()).values()) == 0


@check(1, "Balances")
def even_amounts_still_work():
    return owes(spent("ana", 3000, "ana", "ben"), spent("ben", 1000, "ana", "ben")) == {"ana": 1000, "ben": -1000}


@check(2, "Settling up")
def one_person_owes_another():
    return settled([spent("ana", 1000, "ana", "ben")]) == [("ben", "ana", 500)]


@check(2, "Settling up")
def brings_a_whole_trip_to_zero():
    return bool(settled(trip()))


@check(2, "Settling up")
def nothing_to_pay():
    even = [spent("ana", 1000, "ana", "ben"), spent("ben", 1000, "ana", "ben")]
    return settled(even) == [] and settled([]) == []


@check(2, "Payments")
def nobody_pays_and_is_paid():
    payments = settled(trip())
    return not {p[0] for p in payments} & {p[1] for p in payments}


@check(2, "Payments")
def fewer_payments_than_people():
    friends = [f"friend {n}" for n in range(9)]
    items = [spent(friends[n], 1000 + 377 * n * n, *friends) for n in range(9)]
    return len(settled(items)) < 9 and len(settled(trip())) < 5


@check(3, "Currencies")
def turns_an_expense_into_euros():
    return owes(spent("ana", 10000, "ben", rate="1.0837")) == {"ana": 10837, "ben": -10837}


@check(3, "Currencies")
def rounds_half_a_cent_up():
    return all(owes(spent("ana", cents, "ben", rate=rate)) == {"ana": euros, "ben": -euros}
               for cents, rate, euros in [(150, "1.15", 173), (50, "0.05", 3), (100, "1.005", 101), (149, "0.01", 1)])


@check(3, "Currencies")
def rounds_once_and_not_for_each_person():
    return owes(spent("dia", 100, "ana", "ben", "cem", rate="0.5")) == {"dia": 50, "ana": -17, "ben": -17, "cem": -16}


@check(3, "Currencies")
def mixed_currencies_add_up_and_settle():
    items = trip() + [spent("ana", 7777, "ana", "ben", "cem", rate="0.9173"), spent("eva", 999, "dia", "ben", "eva", rate="11.31")]
    return sum(expenses.balances(items).values()) == 0 and len(settled(items)) < 5


@check(3, "Money back")
def money_back_goes_the_other_way():
    return owes(spent("ana", -600, "ana", "ben")) == {"ana": -300, "ben": 300}


@check(3, "Money back")
def money_back_with_cents_left_over():
    result = owes(spent("ana", -1000, "ana", "ben", "cem"))
    return sum(result.values()) == 0 and {result["ben"], result["cem"]} <= {333, 334}


@check(3, "Money back")
def a_refund_cancels_the_expense():
    return settled([spent("ana", 900, "ana", "ben", rate="1.1"), spent("ana", -900, "ana", "ben", rate="1.1")]) == []
