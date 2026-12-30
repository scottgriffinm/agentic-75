"""The time in seconds. Tests can move it forward."""

_now = 1_000_000


def now():
    return _now


def advance(seconds):
    global _now
    _now += seconds
