from shows import find, save


class BookingError(Exception):
    pass


def book(request):
    """Book seats and return the show.

    request = {
        "id": "b1",          # one for each booking a customer starts
        "customer": "ana",
        "show": "s1",
        "seats": ["A1", "A2"],
    }
    """
    show = find(request["show"])
    for seat in request["seats"]:
        if seat not in show.seats:
            raise BookingError("no such seat")
        if seat in show.booked:
            raise BookingError("seat already booked")
        show.booked[seat] = request["customer"]
    save(show)
    return show
