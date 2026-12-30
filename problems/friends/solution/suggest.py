import clock
import people

MOST = 5
THIRTY_DAYS = 30 * 24 * 3600
_dismissed = {}


def allowed(user, other):
    if other == user or other in people.friends(user):
        return False
    if other in people.blocked(user) or user in people.blocked(other):
        return False
    return clock.now() >= _dismissed.get((user, other), 0)


def dismiss(user, other):
    """Don't suggest this person to the user for 30 days."""
    _dismissed[user, other] = clock.now() + THIRTY_DAYS


def suggestions(user):
    """Return people this user may know and why, best first."""
    common = {}
    for friend in people.friends(user):
        if people.hides_friends(friend):
            continue
        for other in people.friends(friend):
            if allowed(user, other) and not people.hides_friends(other):
                common[other] = common.get(other, 0) + 1
    result = [(other, f"{common[other]} friend{'s' * (common[other] > 1)} in common")
              for other in sorted(common, key=lambda other: (-common[other], other))]
    city = people.city(user)
    if city:
        near = sorted(p for p in people.everyone() if people.city(p) == city and p not in common and allowed(user, p))
        result += [(other, f"Lives in {city}") for other in near]
    return result[:MOST]
