"""The people who use the app."""

_people = {}


def add(name, city=None, hides_friends=False):
    _people[name] = {"city": city, "hides": hides_friends, "friends": [], "blocked": set()}


def connect(a, b):
    """Make two people friends."""
    _people[a]["friends"].append(b)
    _people[b]["friends"].append(a)


def block(user, other):
    _people[user]["blocked"].add(other)


def friends(user):
    return list(_people[user]["friends"])


def blocked(user):
    """Return everyone this user has blocked."""
    return set(_people[user]["blocked"])


def city(user):
    return _people[user]["city"]


def hides_friends(user):
    return _people[user]["hides"]


def everyone():
    return list(_people)


def clear():
    _people.clear()
