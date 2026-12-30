"""In-memory store for shows. Every web server uses the same one."""
from copy import deepcopy

_shows = {}
_before_save = []


class Changed(Exception):
    """Another server saved this show after you read it."""


class Show:
    def __init__(self, id, seats):
        self.id = id
        self.seats = seats
        self.booked = {}  # seat -> customer, printed on the tickets
        self.held = {}  # seat -> (customer, when the hold ends)
        self.paying = {}  # seat -> booking being paid
        self.unanswered = {}  # booking -> when its payment got no answer
        self.done = set()
        self.version = 0


def create(id, seats):
    _shows[id] = Show(id, seats)


def find(id):
    """Return a copy. Save it to keep changes."""
    return deepcopy(_shows.get(id))


def save(show):
    """Save the show, whatever is stored now."""
    if _before_save:
        _before_save.pop(0)()
    _store(show)


def save_if_unchanged(show):
    """Save the show, or raise Changed if another server saved it first."""
    if _before_save:
        _before_save.pop(0)()
    if _shows[show.id].version != show.version:
        raise Changed()
    _store(show)


def _store(show):
    show.version = _shows[show.id].version + 1
    _shows[show.id] = deepcopy(show)


def before_next_save(action):
    """For tests: run something on another server just before the next save."""
    _before_save.append(action)


def clear():
    _shows.clear()
    _before_save.clear()
