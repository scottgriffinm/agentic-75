"""A stand-in for the computer that runs the jobs."""

ran = []
_fails = {}
_restarts = set()


class Failed(Exception):
    """The job stopped with an error."""


class Restarted(BaseException):
    """The computer restarted, so the program stopped here."""


def run(name):
    """Run a job until it is finished."""
    ran.append(name)
    if name in _restarts:
        _restarts.remove(name)
        raise Restarted()
    if _fails.get(name, 0) > 0:
        _fails[name] -= 1
        raise Failed(name)


def fail(name, times):
    """For tests: let a job fail this many times."""
    _fails[name] = times


def restart_during(name):
    """For tests: restart the computer the next time this job runs."""
    _restarts.add(name)


def clear():
    ran.clear()
    _fails.clear()
    _restarts.clear()
