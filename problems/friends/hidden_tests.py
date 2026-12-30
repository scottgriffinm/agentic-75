DAY = 24 * 3600


def meet(*pairs, hidden=(), city=None):
    """Add everyone in pairs such as "ana ben" and make them friends."""
    for name in sorted({name for pair in pairs for name in pair.split()}):
        people.add(name, city, name in hidden)
    for pair in pairs:
        people.connect(*pair.split())


def names(user="ana"):
    return [s if isinstance(s, str) else s[0] for s in suggest.suggestions(user)]


def pairs(user="ana"):
    return [tuple(s) for s in suggest.suggestions(user)]


COMMON = ["ana ben", "ana cem", "ben dia", "cem dia", "ben eva"]


@check(1, "Blocked people")
def someone_the_user_blocked():
    meet(*COMMON)
    people.block("ana", "dia")
    return names() == ["eva"]


@check(1, "Blocked people")
def someone_who_blocked_the_user():
    meet(*COMMON)
    people.block("dia", "ana")
    return names() == ["eva"]


@check(1, "Blocked people")
def other_people_still_see_them():
    meet(*COMMON)
    people.block("ana", "dia")
    return "dia" in names("eva")


@check(1, "Best people first")
def most_friends_in_common():
    meet(*COMMON)
    return names() == ["dia", "eva"]


@check(1, "Best people first")
def ties_are_alphabetical():
    meet("ana ben", "ben zoe", "ben max", "ben kim")
    return names() == ["kim", "max", "zoe"]


@check(2, "Shorter lists")
def five_people_at_most():
    meet("ana ben", "ana cem", "cem p7", *[f"ben p{n}" for n in range(9)])
    return names() == ["p7", "p0", "p1", "p2", "p3"]


@check(2, "Fuller lists")
def new_users_see_their_city():
    for name in ["zoe", "max", "kim", "new"]:
        people.add(name, "Oslo")
    people.add("far", "Rome")
    return names("new") == ["kim", "max", "zoe"]


@check(2, "Fuller lists")
def friends_of_friends_come_before_the_city():
    meet("ana ben", "ben zoe", city="Oslo")
    people.add("kim", "Oslo")
    return names() == ["zoe", "kim"]


@check(2, "Fuller lists")
def nobody_blocked_comes_from_the_city():
    for name in ["ana", "kim", "max", "zoe"]:
        people.add(name, "Oslo")
    people.block("ana", "kim")
    people.block("max", "ana")
    return names() == ["zoe"]


@check(2, "Fuller lists")
def people_without_a_city_are_not_neighbours():
    people.add("ana")
    people.add("kim")
    return names() == []


@check(2, "Dismissed people")
def a_dismissed_person_stays_away_for_thirty_days():
    meet(*COMMON, city="Oslo")
    suggest.dismiss("ana", "dia")
    clock.advance(30 * DAY - 10)
    before = names()
    clock.advance(20)
    return before == ["eva"] and names() == ["dia", "eva"]


@check(2, "Dismissed people")
def the_next_person_takes_the_place():
    meet("ana ben", *[f"ben p{n}" for n in range(7)])
    suggest.dismiss("ana", "p0")
    return names() == ["p1", "p2", "p3", "p4", "p5"]


@check(2, "Dismissed people")
def only_for_the_user_who_dismissed():
    meet(*COMMON)
    suggest.dismiss("ana", "dia")
    return "ana" in names("dia")


@check(3, "Reasons")
def says_how_many_friends_in_common():
    meet(*COMMON)
    return pairs() == [("dia", "2 friends in common"), ("eva", "1 friend in common")]


@check(3, "Reasons")
def says_which_city():
    people.add("ana", "Oslo")
    people.add("kim", "Oslo")
    return pairs() == [("kim", "Lives in Oslo")]


@check(3, "Hidden lists")
def a_hidden_friend_gives_nobody_away():
    meet("ana ben", "ben dia", hidden=["ben"])
    return pairs() == []


@check(3, "Hidden lists")
def a_hidden_friend_is_not_counted():
    meet(*COMMON, "ana fay", "fay eva", hidden=["cem"])
    return pairs() == [("eva", "2 friends in common"), ("dia", "1 friend in common")]


@check(3, "Hidden lists")
def the_suggested_person_hides_their_list():
    meet(*COMMON, hidden=["dia"])
    return pairs() == [("eva", "1 friend in common")]


@check(3, "Hidden lists")
def they_can_still_come_from_the_city():
    meet("ana ben", "ben dia", hidden=["dia"], city="Oslo")
    return pairs() == [("dia", "Lives in Oslo")]


@check(3, "Hidden lists")
def hiding_your_own_list_changes_nothing_for_you():
    meet(*COMMON, hidden=["ana"])
    return pairs() == [("dia", "2 friends in common"), ("eva", "1 friend in common")]
