import clock

LIMIT = 10
SECONDS = 60
_minute = None
_count = 0


def allow(user):
    """Return whether this user may make a request now."""
    global _minute, _count
    minute = clock.now() // SECONDS
    if minute != _minute:
        _minute, _count = minute, 0
    _count += 1
    return _count <= LIMIT


def clear():
    global _minute, _count
    _minute, _count = None, 0
