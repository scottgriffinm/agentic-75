import os
import sys

MINUTE, HOUR = 60, 3600
OURS = ("clock", "database", "shops")


def restart():
    """Switch the machine off and on again. Only the database is left."""
    global updates
    for name, module in list(sys.modules.items()):
        if name not in OURS and os.path.dirname(getattr(module, "__file__", None) or "") == os.getcwd():
            del sys.modules[name]
    updates = __import__("updates")


def accept(id, shop="bikes", order=None):
    updates.accept({"id": id, "shop": shop, "order": order or id, "status": "shipped"})


def run(seconds, pause=5):
    end = clock.now() + seconds
    while clock.now() < end:
        before = clock.now()
        updates.work()
        if clock.now() == before:
            clock.advance(pause)


def run_until_switched_off():
    shops.during_next_send(shops.switch_off)
    try:
        run(MINUTE)
    except shops.SwitchedOff:
        restart()
        return True


@check(1, "Sending")
def every_update_arrives():
    for n in range(20):
        accept(f"u{n}", f"shop{n % 4}")
    run(MINUTE)
    return all(len(shops.received(f"shop{n}")) == 5 for n in range(4))


@check(1, "Sending")
def each_update_is_sent_once():
    accept("u1")
    run(HOUR)
    return len(shops.tries("bikes")) == 1


@check(1, "Sending")
def the_customer_does_not_wait_for_the_shop():
    shops.go_down("bikes", HOUR)
    before = clock.now()
    accept("u1")
    return clock.now() == before and not shops.tries("bikes")


@check(1, "Shops that are down")
def tries_again_later():
    shops.go_down("bikes", 5 * HOUR)
    accept("u1")
    run(6 * HOUR + MINUTE, 30)
    return shops.received("bikes") == ["u1"]


@check(1, "Shops that are down")
def still_trying_after_most_of_a_day():
    shops.go_down("bikes", 22 * HOUR)
    accept("u1")
    run(23 * HOUR + 5 * MINUTE, 60)
    return shops.received("bikes") == ["u1"]


@check(1, "Shops that are down")
def stops_after_a_day():
    shops.go_down("bikes", 1000 * HOUR)
    accept("u1")
    run(25 * HOUR, 60)
    tries = len(shops.tries("bikes"))
    run(5 * HOUR, 60)
    return tries and len(shops.tries("bikes")) == tries


@check(1, "Restarts")
def nothing_is_lost_when_a_machine_restarts():
    accept("u1")
    restart()
    run(HOUR)
    return shops.received("bikes") == ["u1"]


@check(1, "Restarts")
def nothing_is_lost_when_a_machine_dies_while_sending():
    accept("u1")
    accept("u2", "books")
    off = run_until_switched_off()
    run(HOUR)
    return off and shops.received("bikes") == ["u1"] and shops.received("books") == ["u2"]


@check(2, "Other shops")
def one_shop_that_is_down_does_not_slow_the_rest():
    shops.go_down("bikes", 5 * HOUR)
    for n in range(200):
        accept(f"b{n}")
    run(10 * MINUTE)
    accept("u1", "books")
    run(MINUTE)
    return shops.received("books") == ["u1"]


@check(2, "Other shops")
def one_busy_shop_does_not_slow_the_rest():
    for n in range(1500):
        accept(f"b{n}")
    accept("u1", "books")
    run(MINUTE)
    return shops.received("books") == ["u1"]


@check(2, "The shop that is down")
def tries_at_most_once_a_minute():
    shops.go_down("bikes", 5 * HOUR)
    for n in range(50):
        accept(f"b{n}")
    run(2 * HOUR)
    tries = shops.tries("bikes")
    return tries and all(later - earlier >= MINUTE for earlier, later in zip(tries, tries[1:]))


@check(2, "The shop that is down")
def gets_everything_it_missed():
    shops.go_down("bikes", 3 * HOUR)
    for n in range(200):
        accept(f"b{n}")
    run(4 * HOUR + MINUTE)
    return sorted(shops.received("bikes")) == sorted(f"b{n}" for n in range(200))


@check(3, "Several machines")
def two_machines_never_send_the_same_update():
    accept("u1")
    shops.during_next_send(lambda: updates.work())
    run(HOUR)
    return len(shops.tries("bikes")) == 1


@check(3, "Several machines")
def another_machine_helps_other_shops():
    accept("u1")
    accept("u2", "books")
    shops.during_next_send(lambda: updates.work())
    updates.work()
    return shops.received("bikes") == ["u1"] and shops.received("books") == ["u2"]


@check(3, "Several machines")
def another_machine_takes_over_within_ten_minutes():
    accept("u1")
    off = run_until_switched_off()
    run(10 * MINUTE)
    return off and shops.received("bikes") == ["u1"]


@check(3, "The right order")
def two_machines_keep_the_order():
    for n in range(5):
        accept(f"u{n}", order="o1")
    for _ in range(5):
        shops.during_next_send(lambda: updates.work())
    run(HOUR)
    return shops.received("bikes") == [f"u{n}" for n in range(5)]


@check(3, "The right order")
def a_shop_that_comes_back_gets_them_in_order():
    shops.go_down("bikes", 10 * MINUTE)
    accept("u1", order="o1")
    run(9 * MINUTE)
    accept("u2", order="o1")
    run(2 * HOUR)
    return shops.received("bikes") == ["u1", "u2"]


@check(3, "The right order")
def a_machine_that_dies_does_not_mix_them_up():
    accept("u1", order="o1")
    accept("u2", order="o1")
    off = run_until_switched_off()
    run(HOUR)
    return off and shops.received("bikes") == ["u1", "u2"]


def setup():
    database.clear()
    restart()
