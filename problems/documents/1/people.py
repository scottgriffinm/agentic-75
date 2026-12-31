"""The teams, and who is in them."""

_teams = {}


def join(person, team):
    _teams[person] = team


def leave(person):
    _teams.pop(person, None)


def team(person):
    """The team someone is in, or None."""
    return _teams.get(person)


def clear():
    _teams.clear()
