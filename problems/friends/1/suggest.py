import people


def suggestions(user):
    """Return people this user may know, best first."""
    friends = people.friends(user)
    common = {}
    for friend in friends:
        for other in people.friends(friend):
            if other != user and other not in friends:
                common[other] = common.get(other, 0) + 1
    return sorted(common, key=lambda other: -common[other])
