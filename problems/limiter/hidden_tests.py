import sys


def send(count, user="ana"):
    """Send requests and return how many were allowed."""
    return sum(bool(limiter.allow(user)) for _ in range(count))


def another_server():
    """Load the limiter again, with its own memory and the same store."""
    mine = sys.modules.pop("limiter")
    other = __import__("limiter")
    sys.modules["limiter"] = mine
    return other


@check(1, "Fair for everyone")
def one_user_does_not_block_another():
    send(50)
    return send(10, "ben") == 10 and send(1) == 0


@check(1, "Limit")
def ten_requests_and_no_more():
    return send(15) == 10


@check(1, "Limit")
def the_limit_holds_around_a_full_minute():
    clock.advance(50)
    first = send(10)
    clock.advance(20)
    return first == 10 and send(10) == 0


@check(1, "Limit")
def old_requests_stop_counting_one_by_one():
    send(4)
    clock.advance(30)
    send(6)
    clock.advance(31)
    return send(10) == 4


@check(1, "Limit")
def refused_requests_do_not_count():
    send(10)
    for _ in range(5):
        clock.advance(10)
        send(5)
    clock.advance(11)
    return send(10) == 10


@check(2, "Waiting")
def says_how_long_to_wait():
    send(10)
    clock.advance(20)
    return limiter.wait("ana") == 40


@check(2, "Waiting")
def no_wait_when_a_request_is_allowed():
    send(9)
    return limiter.wait("ana") == 0 and limiter.wait("new") == 0


@check(2, "Waiting")
def asking_does_not_count():
    for _ in range(30):
        limiter.wait("ana")
    return send(11) == 10


@check(2, "Waiting")
def waiting_that_long_is_enough():
    for _ in range(10):
        send(1)
        clock.advance(3)
    clock.advance(limiter.wait("ana"))
    return send(2) == 1


@check(2, "Bigger requests")
def a_cost_counts_as_that_many():
    return limiter.allow("ana", 5) and limiter.allow("ana", 4) and not limiter.allow("ana", 2) and send(5) == 1


@check(2, "Bigger requests")
def waits_until_a_bigger_request_fits():
    limiter.allow("ana", 4)
    clock.advance(10)
    limiter.allow("ana", 4)
    clock.advance(10)
    return limiter.wait("ana", 2) == 0 and limiter.wait("ana", 5) == 40 and limiter.wait("ana", 7) == 50


@check(2, "Bigger requests")
def some_requests_can_never_be_allowed():
    return limiter.wait("ana", 11) is None and not limiter.allow("ana", 11) and limiter.wait("ana", 10) == 0


@check(3, "Several servers")
def servers_count_together():
    other = another_server()
    return send(5) == 5 and sum(other.allow("ana") for _ in range(6)) == 5 and limiter.wait("ana") == 60


@check(3, "Several servers")
def two_servers_at_the_same_moment():
    other = another_server()
    send(9)
    store.before_next_write(lambda: other.allow("ana"))
    return not limiter.allow("ana")


@check(3, "Several servers")
def both_requests_count_when_there_is_room():
    other = another_server()
    store.before_next_write(lambda: other.allow("ana"))
    return limiter.allow("ana") and send(10) == 8


@check(3, "Store away")
def people_get_in_while_the_store_is_away():
    store.go_away()
    return limiter.wait("ana") == 0 and limiter.allow("ana") and limiter.allow("ben", 5)


@check(3, "Store away")
def one_user_is_still_limited():
    store.go_away()
    return send(100) <= 10 and send(1, "ben") == 1


@check(3, "Store away")
def allowed_again_a_minute_later():
    store.go_away()
    send(100)
    clock.advance(61)
    return send(1) == 1


@check(3, "Store away")
def servers_count_together_again_when_it_is_back():
    store.go_away()
    send(3)
    store.come_back()
    clock.advance(61)
    other = another_server()
    return send(5) == 5 and sum(other.allow("ana") for _ in range(6)) == 5
