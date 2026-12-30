import clock
import payments
from shows import Changed, find, save_if_unchanged

TEN_MINUTES, HOUR, MOST_HELD, PRICE = 600, 3600, 6, 1200


class BookingError(Exception):
    pass


def change(request, step):
    """Apply a step to the newest version of the show, however busy it is."""
    while True:
        show = find(request["show"])
        step(show, request)
        try:
            save_if_unchanged(show)
        except Changed:
            continue
        return show


def key_of(request):
    return request["customer"], request["id"]


def check_free(show, request):
    show.held = {seat: hold for seat, hold in show.held.items() if hold[1] >= clock.now()}
    for seat in request["seats"]:
        if seat not in show.seats:
            raise BookingError("no such seat")
        if show.unanswered.get(show.paying.get(seat), clock.now()) + HOUR < clock.now():
            payments.refund(show.paying[seat])
            forget(show, show.paying[seat])
        if seat in show.booked or show.paying.get(seat, key_of(request)) != key_of(request):
            raise BookingError("seat already booked")
        if seat in show.held and show.held[seat][0] != request["customer"]:
            raise BookingError("seat is held")


def forget(show, key):
    show.unanswered.pop(key, None)
    show.paying = {seat: k for seat, k in show.paying.items() if k != key}


def keep(show, request):
    check_free(show, request)
    customer = request["customer"]
    mine = [seat for seat, hold in show.held.items() if hold[0] == customer]
    if len({*mine, *request["seats"]}) > MOST_HELD:
        raise BookingError("too many seats")
    for seat in request["seats"]:
        show.held.setdefault(seat, (customer, clock.now() + TEN_MINUTES))


def reserve(show, request):
    if key_of(request) in show.done:
        return
    show.unanswered.pop(key_of(request), None)
    check_free(show, request)
    for seat in request["seats"]:
        show.paying[seat] = key_of(request)


def release(show, request):
    forget(show, key_of(request))


def wait(show, request):
    show.unanswered[key_of(request)] = clock.now()


def finish(show, request):
    for seat in request["seats"]:
        show.paying.pop(seat, None)
        show.held.pop(seat, None)
        show.booked[seat] = request["customer"]
    show.done.add(key_of(request))


def hold(request):
    """Keep seats for ten minutes and return the show."""
    return change(request, keep)


def book(request):
    """Take payment, book seats and return the show."""
    show = change(request, reserve)
    if key_of(request) in show.done:
        return show
    key = key_of(request)
    try:
        payments.charge(key, request["customer"], PRICE * len(request["seats"]))
    except payments.Declined:
        change(request, release)
        raise BookingError("card declined")
    except payments.Timeout:
        change(request, wait)
        raise BookingError("no answer about the payment, so try again")
    return change(request, finish)
