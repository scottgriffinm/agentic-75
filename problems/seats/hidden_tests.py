MINUTE, PRICE = 60, 1200
SEATS = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4"]


def ask(action, customer, seats, id=None):
    try:
        action({"id": id or f"{customer}-{'-'.join(seats)}", "customer": customer, "show": "s1", "seats": list(seats)})
        return True
    except Exception:
        return False


def book(customer, *seats, id=None):
    return ask(bookings.book, customer, seats, id)


def hold(customer, *seats, id=None):
    return ask(bookings.hold, customer, seats, id)


def owner(seat):
    return shows.find("s1").booked.get(seat)


def fair(*customers):
    """Everyone has paid for exactly the seats they have."""
    booked = list(shows.find("s1").booked.values())
    return all(payments.paid(c) == PRICE * booked.count(c) for c in customers)


@check(1, "One person per seat")
def two_people_at_the_same_moment():
    shows.before_next_save(lambda: book("ben", "A1"))
    return not book("ana", "A1") and owner("A1") == "ben"


@check(1, "One person per seat")
def the_loser_gets_no_other_seat():
    shows.before_next_save(lambda: book("ben", "A2"))
    book("ana", "A1", "A2")
    return owner("A1") is None and owner("A2") == "ben"


@check(1, "Other seats")
def both_get_different_seats():
    shows.before_next_save(lambda: book("ben", "A2"))
    return book("ana", "A1") and owner("A1") == "ana" and owner("A2") == "ben"


@check(1, "Other seats")
def a_busy_show_still_sells():
    for n, seat in enumerate(["B1", "B2", "B3"]):
        shows.before_next_save(lambda n=n, seat=seat: rival(f"c{n}", seat))
    return book("ana", "A1") and owner("A1") == "ana" and owner("B3") == "c2"


def rival(customer, seat):
    show = shows.find("s1")
    show.booked[seat] = customer
    shows._store(show)


@check(2, "Holding seats")
def nobody_else_can_book_a_held_seat():
    return hold("ana", "A1") and not book("ben", "A1") and owner("A1") is None


@check(2, "Holding seats")
def nobody_else_can_hold_a_held_seat():
    return hold("ana", "A1") and not hold("ben", "A1", "A2") and hold("cy", "A2")


@check(2, "Holding seats")
def the_holder_can_book():
    return hold("ana", "A1", "A2") and book("ana", "A1", "A2") and owner("A2") == "ana"


@check(2, "Holding seats")
def two_holds_at_the_same_moment():
    shows.before_next_save(lambda: hold("ben", "A1"))
    hold("ana", "A1")
    return not book("ana", "A1") and book("ben", "A1")


@check(2, "Holding seats")
def a_booked_seat_cannot_be_held():
    book("ben", "A1")
    return not hold("ana", "A1") and hold("ana", "A2")


@check(2, "Ten minutes")
def a_seat_is_free_after_ten_minutes():
    hold("ana", "A1")
    clock.advance(10 * MINUTE + 1)
    return book("ben", "A1") and owner("A1") == "ben"


@check(2, "Ten minutes")
def a_seat_is_still_held_after_nine_minutes():
    hold("ana", "A1")
    clock.advance(9 * MINUTE)
    return not book("ben", "A1") and book("ana", "A1")


@check(2, "Ten minutes")
def holding_again_does_not_add_time():
    hold("ana", "A1", id="h1")
    clock.advance(8 * MINUTE)
    hold("ana", "A1", id="h2")
    clock.advance(3 * MINUTE)
    return book("ben", "A1")


@check(2, "Six seats")
def six_is_fine_and_seven_is_not():
    return not hold("ana", *SEATS[:7]) and hold("ana", *SEATS[:6])


@check(2, "Six seats")
def several_holds_count_together():
    return hold("ana", *SEATS[:4]) and not hold("ana", *SEATS[4:7]) and hold("ana", *SEATS[4:6])


@check(2, "Six seats")
def old_holds_do_not_count():
    hold("ana", *SEATS[:6])
    clock.advance(10 * MINUTE + 1)
    return hold("ana", *SEATS[6:8])


@check(3, "Payments")
def pays_for_every_seat():
    return book("ana", "A1", "A2") and payments.paid("ana") == 2 * PRICE


@check(3, "Payments")
def pressing_book_again_pays_once():
    book("ana", "A1", id="b1")
    book("ana", "A1", id="b1")
    return owner("A1") == "ana" and payments.paid("ana") == PRICE


@check(3, "Payments")
def pressing_book_again_shows_the_booking():
    book("ana", "A1", id="b1")
    return book("ana", "A1", id="b1")


@check(3, "Payments")
def a_taken_seat_costs_nothing():
    book("ben", "A1")
    return not book("ana", "A1") and fair("ana", "ben")


@check(3, "Failed payments")
def a_declined_card_gets_no_seat():
    payments.next_result("declined")
    return not book("ana", "A1") and owner("A1") is None


@check(3, "Failed payments")
def others_can_buy_after_a_declined_card():
    payments.next_result("declined")
    book("ana", "A1")
    return book("ben", "A1") and owner("A1") == "ben"


@check(3, "Failed payments")
def trying_again_after_no_answer_pays_once():
    payments.next_result("timeout, taken")
    book("ana", "A1", id="b1")
    book("ana", "A1", id="b1")
    return owner("A1") == "ana" and payments.paid("ana") == PRICE


@check(3, "Slow payments")
def someone_else_books_during_a_payment():
    payments.during_next_charge(lambda: book("ben", "A1"))
    book("ana", "A1")
    return owner("A1") in ("ana", "ben") and fair("ana", "ben")


@check(3, "Slow payments")
def the_hold_runs_out_during_a_payment():
    def later():
        clock.advance(11 * MINUTE)
        book("ben", "A1")
    hold("ana", "A1")
    payments.during_next_charge(later)
    book("ana", "A1")
    return owner("A1") in ("ana", "ben") and fair("ana", "ben")


@check(3, "Slow payments")
def another_seat_sells_during_a_payment():
    payments.during_next_charge(lambda: book("ben", "A2"))
    return book("ana", "A1") and owner("A1") == "ana" and owner("A2") == "ben" and fair("ana", "ben")


@check(3, "Slow payments")
def no_answer_and_someone_else_comes_later():
    payments.next_result("timeout, taken")
    hold("ana", "A1")
    book("ana", "A1", id="b1")
    clock.advance(11 * MINUTE)
    book("ben", "A1")
    book("ana", "A1", id="b1")
    return owner("A1") in ("ana", "ben") and fair("ana", "ben")


@check(3, "Failed payments")
def a_seat_is_not_lost_when_nobody_answers_or_returns():
    payments.next_result("timeout, taken")
    book("ana", "A1", id="b1")
    clock.advance(24 * 60 * MINUTE)
    return book("ben", "A1") and owner("A1") == "ben" and payments.paid("ben") == PRICE


@check(3, "Failed payments")
def money_goes_back_when_the_seat_goes_to_someone_else():
    payments.next_result("timeout, taken")
    book("ana", "A1", id="b1")
    clock.advance(24 * 60 * MINUTE)
    return book("ben", "A1") and payments.paid("ana") == 0


def setup():
    shows.create("s1", SEATS)
