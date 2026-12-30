def accept(update):
    """Take an update from the website. The customer is waiting, so return right away.

    update = {
        "id": "u1",          # different for every update
        "shop": "bikes",
        "order": "o1",
        "status": "shipped",
    }
    """
    raise NotImplementedError


def work():
    """Do the next bit of work, if there is any, and return.

    Our machines call this again and again, all day long.
    """
    raise NotImplementedError
