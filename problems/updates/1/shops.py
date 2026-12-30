"""A stand-in for the shops' own servers."""
import clock

_down_until = {}
_during = []
_tries = []
_received = []


class Down(Exception):
    """The shop didn't answer."""


class SwitchedOff(BaseException):
    """This machine lost power. Nothing after this line runs, so don't catch it."""


def send(shop, update):
    """Send one update to a shop.

    It takes a tenth of a second, or 30 seconds and then Down if the shop doesn't answer.
    """
    _tries.append((clock.now(), shop, update["id"]))
    if _during:
        _during.pop(0)()
    if clock.now() < _down_until.get(shop, 0):
        clock.advance(30)
        raise Down()
    clock.advance(0.1)
    _received.append((clock.now(), shop, update["id"]))


def received(shop):
    """The ids of the updates a shop has, in the order they arrived."""
    return [id for _, name, id in _received if name == shop]


def tries(shop):
    """When we tried to send something to a shop."""
    return [when for when, name, _ in _tries if name == shop]


def go_down(shop, seconds):
    """For tests: stop answering for a while."""
    _down_until[shop] = clock.now() + seconds


def during_next_send(action):
    """For tests: run something while an update is on its way."""
    _during.append(action)


def switch_off():
    """For tests: use with during_next_send to switch a machine off."""
    raise SwitchedOff()


def clear():
    _down_until.clear()
    _during.clear()
    _tries.clear()
    _received.clear()
