"""A stand-in for the store that all servers share."""
from copy import deepcopy

_values = {}
_before_write = []
_away = False


class Unavailable(Exception):
    """The store didn't answer."""


def read(key):
    """Return the value and its version, or (None, 0) when nothing is stored."""
    _answer()
    value, version = _values.get(key, (None, 0))
    return deepcopy(value), version


def write(key, value, version):
    """Store the value and return True, or return False when it changed after you read that version."""
    _answer()
    if _before_write:
        _before_write.pop(0)()
    if _values.get(key, (None, 0))[1] != version:
        return False
    _values[key] = deepcopy(value), version + 1
    return True


def _answer():
    if _away:
        raise Unavailable()


def before_next_write(action):
    """For tests: run something on another server just before the next write."""
    _before_write.append(action)


def go_away():
    """For tests: stop answering."""
    global _away
    _away = True


def come_back():
    """For tests: answer again."""
    global _away
    _away = False


def clear():
    _values.clear()
    _before_write.clear()
    come_back()
