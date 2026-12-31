"""Run a problem's hidden tests, each on freshly loaded code. Usage: run_checks.py HIDDEN_TESTS PART"""
import glob
import json
import os
import signal
import sys

SECONDS = 4
sys.path.insert(0, os.getcwd())
checks, results = [], []


class Stuck(BaseException):
    pass


def stuck(*_):
    raise Stuck()


def check(stage, group):
    def add(f):
        checks.append((stage, group, f))
        return f
    return add


space = {"check": check}
with open(sys.argv[1], encoding="utf-8") as file:
    exec(file.read(), space)
problem = os.path.dirname(os.path.abspath(sys.argv[1]))
ours = {os.path.basename(path)[:-3] for path in glob.glob(os.path.join(glob.escape(problem), "*", "*.py"))}
modules = [name[:-3] for name in sorted(glob.glob("*.py")) if not name.startswith(("_", "test"))]
signal.signal(signal.SIGALRM, stuck)
for stage, group, f in checks:
    if stage > int(sys.argv[2]):
        continue
    for module in modules:
        sys.modules.pop(module, None)
        space.pop(module, None)
    signal.setitimer(signal.ITIMER_REAL, SECONDS)
    try:
        for module in filter(ours.__contains__, modules):
            try:
                space[module] = __import__(module)
            except Exception:
                pass
        space.get("setup", lambda: None)()
        ok = bool(f())
    except (Exception, Stuck):
        ok = False
    signal.setitimer(signal.ITIMER_REAL, 0)
    results.append({"name": f.__name__, "group": group, "ok": ok})
print("\n" + json.dumps(results))
