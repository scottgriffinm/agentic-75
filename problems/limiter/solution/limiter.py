import clock
import store

LIMIT = 10
SECONDS = 60
_local = {}


def recent(times):
    return [time for time in times or [] if clock.now() - time < SECONDS]


def allow(user, cost=1):
    """Return whether this user may make a request now."""
    while True:
        try:
            saved, version = store.read(user)
            times = recent(saved)
            if len(times) + cost > LIMIT:
                return False
            if store.write(user, times + [clock.now()] * cost, version):
                return True
        except store.Unavailable:
            times = _local[user] = recent(_local.get(user))
            if len(times) + cost > LIMIT:
                return False
            times += [clock.now()] * cost
            return True


def wait(user, cost=1):
    """Return the seconds until a request is allowed, or None when it never is."""
    if cost > LIMIT:
        return None
    try:
        times = recent(store.read(user)[0])
    except store.Unavailable:
        times = recent(_local.get(user))
    too_many = len(times) + cost - LIMIT
    return 0 if too_many <= 0 else times[too_many - 1] + SECONDS - clock.now()


def clear():
    _local.clear()
    store.clear()
