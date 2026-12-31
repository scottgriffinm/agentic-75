FAR = (90, 90)


def drivers(**places):
    d = dispatch.Dispatch()
    for name, place in places.items():
        d.online(name, place)
    return d


def fails(action):
    try:
        action()
    except ValueError:
        return True
    return False


@check(1, "Offers")
def whoever_waits_longest_goes_first():
    d = drivers(ana=(0, 0), ben=(9, 9))
    d.order("o1", (0, 2), FAR)
    d.order("o2", (0, 0), FAR)
    return d.offers() == {"ana": "o1", "ben": "o2"}


@check(1, "Offers")
def one_order_for_each_driver():
    d = drivers(ana=(0, 0))
    d.order("o1", (1, 1), FAR)
    d.order("o2", (30, 30), (50, 50))
    first = d.offers()
    d.accept("ana")
    return first == {"ana": "o1"} and d.offers() == {}


@check(1, "Offers")
def an_offer_stays_with_its_driver():
    d = drivers(ana=(9, 9))
    d.order("o1", (0, 0), FAR)
    before = d.offers()
    d.online("ben", (0, 0))
    return before == d.offers() == {"ana": "o1"}


@check(1, "Offers")
def orders_wait_for_a_driver():
    d = drivers()
    d.order("o1", (0, 0), FAR)
    before = d.offers()
    d.online("ana", (5, 5))
    return before == {} and d.offers() == {"ana": "o1"}


@check(1, "Offers")
def streets_have_corners():
    d = drivers(ana=(3, 3), ben=(0, 5))
    d.order("o1", (0, 0), FAR)
    return d.offers() == {"ben": "o1"}


@check(1, "Deliveries")
def drivers_go_on_from_the_customer():
    d = drivers(ana=(0, 0), ben=(8, 8))
    d.order("o1", (0, 0), (20, 20))
    d.offers()
    d.accept("ana")
    d.delivered("ana")
    d.order("o2", (19, 19), FAR)
    d.order("o3", (0, 0), FAR)
    return d.offers() == {"ana": "o2", "ben": "o3"}


@check(1, "Deliveries")
def drivers_who_stop_get_nothing():
    d = drivers(ana=(0, 0), ben=(8, 8))
    d.offline("ana")
    d.order("o1", (0, 0), FAR)
    return d.offers() == {"ben": "o1"}


@check(2, "Drivers who say no")
def the_next_closest_is_asked():
    d = drivers(ana=(0, 0), ben=(9, 9), cem=(5, 5))
    d.order("o1", (0, 0), FAR)
    d.offers()
    d.decline("ana")
    return d.offers() == {"cem": "o1"}


@check(2, "Drivers who say no")
def they_still_get_other_orders():
    d = drivers(ana=(0, 0))
    d.order("o1", (0, 0), FAR)
    d.offers()
    d.online("ben", (9, 9))
    d.decline("ana")
    d.order("o2", (0, 0), FAR)
    return d.offers() == {"ben": "o1", "ana": "o2"}


@check(2, "Drivers who say no")
def nobody_is_asked_twice_while_someone_is_left():
    d = drivers(ana=(0, 0), ben=(9, 9))
    d.order("o1", (9, 9), (20, 20))
    d.offers()
    d.accept("ben")
    d.order("o2", (0, 0), FAR)
    d.offers()
    d.decline("ana")
    waiting = d.offers()
    d.delivered("ben")
    return waiting == {} and d.offers() == {"ben": "o2"}


@check(2, "Drivers who say no")
def when_everyone_said_no_we_ask_again():
    d = drivers(ana=(0, 0), ben=(9, 9))
    d.order("o1", (0, 0), FAR)
    asked = []
    for _ in range(4):
        [name] = d.offers()
        asked.append(name)
        d.decline(name)
    return asked == ["ana", "ben", "ana", "ben"]


@check(2, "Drivers who don't answer")
def after_a_minute_someone_else_is_asked():
    d = drivers(ana=(0, 0), ben=(9, 9))
    d.order("o1", (0, 0), FAR)
    d.offers()
    clock.advance(59)
    before = d.offers()
    clock.advance(1)
    return before == {"ana": "o1"} and d.offers() == {"ben": "o1"}


@check(2, "Drivers who don't answer")
def an_answer_that_comes_too_late():
    d = drivers(ana=(0, 0), ben=(9, 9))
    d.order("o1", (0, 0), FAR)
    d.offers()
    clock.advance(61)
    return fails(lambda: d.accept("ana")) and d.offers() == {"ben": "o1"}


@check(2, "Drivers who disappear")
def with_an_offer():
    d = drivers(ana=(0, 0), ben=(9, 9))
    d.order("o1", (0, 0), FAR)
    d.offers()
    d.offline("ana")
    return d.offers() == {"ben": "o1"}


@check(2, "Drivers who disappear")
def with_an_order():
    d = drivers(ana=(0, 0))
    d.order("o1", (0, 0), FAR)
    d.offers()
    d.accept("ana")
    d.order("o2", (0, 0), FAR)
    d.offline("ana")
    d.online("ben", (9, 9))
    return d.offers() == {"ben": "o1"}


@check(3, "Two orders at once")
def the_same_driver_takes_both():
    d = drivers(ana=(9, 9))
    d.order("o1", (5, 5), (0, 0))
    d.offers()
    d.accept("ana")
    d.online("ben", (5, 5))
    d.order("o2", (5, 5), (2, 3))
    return d.offers() == {"ana": "o2"}


@check(3, "Two orders at once")
def only_from_the_same_restaurant():
    d = drivers(ana=(9, 9))
    d.order("o1", (5, 5), (0, 0))
    d.offers()
    d.accept("ana")
    d.order("o2", (5, 6), (0, 0))
    return d.offers() == {}


@check(3, "Two orders at once")
def only_when_the_customers_are_close():
    d = drivers(ana=(9, 9))
    d.order("o1", (5, 5), (0, 0))
    d.offers()
    d.accept("ana")
    d.order("o2", (5, 5), (3, 3))
    return d.offers() == {}


@check(3, "Two orders at once")
def not_after_they_left_the_restaurant():
    d = drivers(ana=(9, 9))
    d.order("o1", (5, 5), (0, 0))
    d.offers()
    d.accept("ana")
    d.picked_up("ana")
    d.order("o2", (5, 5), (0, 0))
    return d.offers() == {}


@check(3, "Two orders at once")
def an_open_offer_ends_when_they_leave():
    d = drivers(ana=(9, 9))
    d.order("o1", (5, 5), (0, 0))
    d.offers()
    d.accept("ana")
    d.order("o2", (5, 5), (0, 0))
    before = d.offers()
    d.picked_up("ana")
    d.online("ben", (9, 9))
    return before == {"ana": "o2"} and d.offers() == {"ben": "o2"}


@check(3, "Two orders at once")
def they_end_at_the_second_customer():
    d = drivers(ana=(5, 5), ben=(0, 3))
    d.order("o1", (5, 5), (0, 0))
    d.order("o2", (5, 5), (0, 5))
    d.offline("ben")
    for _ in range(2):
        d.offers()
        d.accept("ana")
    d.picked_up("ana")
    d.delivered("ana")
    d.delivered("ana")
    d.online("ben", (0, 3))
    d.order("o3", (0, 6), FAR)
    return d.offers() == {"ana": "o3"}


@check(3, "Two orders at once")
def never_three():
    d = drivers(ana=(9, 9))
    for id in ("o1", "o2", "o3"):
        d.order(id, (5, 5), (0, 0))
    for _ in range(2):
        d.offers()
        d.accept("ana")
    return d.offers() == {}


@check(3, "Two orders at once")
def free_after_both_are_delivered():
    d = drivers(ana=(5, 5))
    d.order("o1", (5, 5), (0, 0))
    d.order("o2", (5, 5), (0, 1))
    for _ in range(2):
        d.offers()
        d.accept("ana")
    d.picked_up("ana")
    d.delivered("ana")
    d.order("o3", (5, 5), (0, 1))
    between = d.offers()
    d.delivered("ana")
    return between == {} and d.offers() == {"ana": "o3"}


@check(3, "Two orders at once")
def both_go_back_when_the_driver_disappears():
    d = drivers(ana=(5, 5))
    d.order("o1", (5, 5), (0, 0))
    d.order("o2", (5, 5), (0, 1))
    for _ in range(2):
        d.offers()
        d.accept("ana")
    d.offline("ana")
    d.online("ben", (5, 5))
    d.online("cem", (6, 6))
    return d.offers() == {"ben": "o1", "cem": "o2"}
