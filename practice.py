"""Practice a problem with your own coding agent.

python3 practice.py               see the problems
python3 practice.py start cache   put a problem on your desk
python3 practice.py check cache   run the hidden tests
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROBLEMS = ROOT / "problems"
DESKS = ROOT.parent / "agentic-75-practice"


def names():
    return sorted(p.parent.name for p in PROBLEMS.glob("*/problem.json"))


def load(name):
    if name not in names():
        raise SystemExit(f"There is no problem called {name}. Run python3 practice.py to see them.")
    return json.loads((PROBLEMS / name / "problem.json").read_text(encoding="utf-8"))


def current(desk):
    try:
        return int((desk / ".part").read_text())
    except FileNotFoundError:
        raise SystemExit("Start this problem first.") from None


def task(problem, part):
    lines = [f"# {problem['title']}"]
    for number, stage in enumerate(problem["parts"][:part], 1):
        title = stage.get("title")
        lines += ["", f"## Part {number}" + (f": {title}" if title else ""), "", stage["summary"], ""]
        lines += [f"- {rule}" for rule in stage["requirements"]] + ["", "For example:", ""]
        lines += [f"- {e['request']} → {e['answer']}" for e in stage["examples"]]
    return "\n".join(lines) + "\n"


def open_part(name, desk, part):
    files = PROBLEMS / name / str(part)
    if files.is_dir():
        shutil.copytree(files, desk, dirs_exist_ok=True)
    (desk / "TASK.md").write_text(task(load(name), part), encoding="utf-8")
    (desk / ".part").write_text(str(part))


def start(name, desk):
    load(name)
    if desk.exists():
        raise SystemExit(f"You already started this one. Your work is in {desk}")
    desk.mkdir(parents=True)
    open_part(name, desk, 1)


def check(name, desk):
    part = current(desk)
    command = [sys.executable, "-B", ROOT / "run_checks.py", PROBLEMS / name / "hidden_tests.py", str(part)]
    run = subprocess.run(command, cwd=desk, capture_output=True, text=True, timeout=300)
    if run.returncode:
        raise SystemExit(run.stderr)
    results = json.loads(run.stdout.splitlines()[-1])
    if part < len(load(name)["parts"]) and all(r["ok"] for r in results):
        open_part(name, desk, part + 1)
    return results


def main(args):
    if not args:
        for name in names():
            problem = load(name)
            print(f"{name:10} {problem['level']:7} {problem['about']}")
    elif args[0] == "start" and len(args) == 2:
        start(args[1], DESKS / args[1])
        print(f"Open your agent in {DESKS / args[1]} and read TASK.md")
    elif args[0] == "check" and len(args) == 2:
        desk = DESKS / args[1]
        load(args[1])
        part = current(desk)
        results = check(args[1], desk)
        for group in dict.fromkeys(r["group"] for r in results):
            ok = [r["ok"] for r in results if r["group"] == group]
            print(f"{group}: {sum(ok)} of {len(ok)}")
        if current(desk) > part:
            print(f"Part {part} is done. Part {part + 1} is in TASK.md")
        elif all(r["ok"] for r in results):
            print("You solved the whole problem.")
        else:
            print("Not there yet.")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
