"""Practice a problem with your own coding agent.

python3 practice.py                    see the problems
python3 practice.py start cache        put a problem on your desk
python3 practice.py open cache claude  open your agent there in a new window
python3 practice.py check cache        run the hidden tests
python3 practice.py pages              write the page of every problem
"""
import json
import os
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from shutil import which

ROOT = Path(__file__).resolve().parent
PROBLEMS = ROOT / "problems"
WINDOWS = {"darwin": ["open"], "linux": ["x-terminal-emulator -e", "gnome-terminal --", "konsole -e", "xterm -e"]}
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


def describe(stage):
    lines = [stage["summary"], ""]
    lines += [f"- {rule}" for rule in stage["requirements"]] + ["", "For example:", ""]
    return lines + [f"- {e['request']} → {e['answer']}" for e in stage["examples"]]


def heading(number, stage):
    return f"Follow-up {number}" + (f": {stage['title']}" if stage.get("title") else "")


def prompt(name=None):
    problem = load(name)["title"] if name else "the problems, one by one"
    return f"Clone https://github.com/scottgriffinm/agentic-75\nand interview me on {problem}.\nFollow INTERVIEW.md."


def task(problem, part):
    first, *later = problem["parts"][:part]
    lines = [f"# {problem['title']}", ""] + describe(first)
    for number, stage in enumerate(later, 1):
        lines += ["", f"## {heading(number, stage)}", ""] + describe(stage)
    return "\n".join(lines) + "\n"


def sources(name):
    return ", ".join(f"[{s['company']}]({s['link']})" for s in load(name)["sources"])


def page(name):
    problem = load(name)
    first, *later = problem["parts"]
    lines = [f"# {problem['title']}", "", f"{problem['kind']} · {problem['level']} · [All problems](../../README.md#problems)", "", f"Inspired by: {sources(name)}", ""]
    lines += describe(first) + ["", "## Practice", "", "Paste this into your coding agent, and it will interview you on this problem:", ""]
    lines += ["```text", prompt(name), "```", "", "## Follow-ups", ""]
    for number, stage in enumerate(later, 1):
        lines += ["<details>", f"<summary>{heading(number, stage)}</summary>", ""] + describe(stage) + ["", "</details>", ""]
    lines += ["<details>", "<summary>Questions an interviewer might ask</summary>", ""]
    lines += [f"- {question}" for question in problem["questions"]] + ["", "</details>", ""]
    lines += ["## Files", "", "[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)", ""]
    lines += ["Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose)."]
    return "\n".join(lines) + "\n"


def finished(name):
    questions = "\n".join(f"- {question}" for question in load(name)["questions"])
    return f"All tests pass. Now answer these without your agent:\n{questions}"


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


def launch(command):
    subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)


def open_agent(agent, desk, system=sys.platform):
    """Open the agent in a new terminal window, and return whether that was possible."""
    window = next((w.split() for w in WINDOWS.get(system, []) if which(w.split()[0])), None)
    if not window or not which(agent):
        return False
    script = Path(tempfile.mkdtemp()) / "agent.command"
    lines = ["#!/bin/sh", f"export PATH={shlex.quote(os.environ['PATH'])}", f"cd {shlex.quote(str(desk))} && exec {shlex.quote(agent)}"]
    script.write_text("\n".join(lines) + "\n", encoding="utf-8")
    script.chmod(0o700)
    launch([*window, str(script)])
    return True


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
            print(f"{name:10} {problem['kind']:7} {problem['level']:7} {problem['about']}")
    elif args[0] == "start" and len(args) == 2:
        start(args[1], DESKS / args[1])
        print(f"Open your agent in {DESKS / args[1]} and read TASK.md")
    elif args[0] == "open" and len(args) == 3:
        current(DESKS / args[1])
        if not open_agent(args[2], DESKS / args[1]):
            raise SystemExit(f"Couldn't open {args[2]} in a new window.")
        print(f"{args[2]} is open in {DESKS / args[1]}")
    elif args[0] == "check" and len(args) == 2:
        desk = DESKS / args[1]
        load(args[1])
        part = current(desk)
        results = check(args[1], desk)
        for group in dict.fromkeys(r["group"] for r in results):
            ok = [r["ok"] for r in results if r["group"] == group]
            print(f"{group}: {sum(ok)} of {len(ok)}")
        if current(desk) > part:
            print(f"All tests pass. Follow-up {part} is now in TASK.md")
        elif all(r["ok"] for r in results):
            print(finished(args[1]))
        else:
            print("Not there yet.")
    elif args == ["pages"]:
        for name in names():
            (PROBLEMS / name / "README.md").write_text(page(name), encoding="utf-8")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
