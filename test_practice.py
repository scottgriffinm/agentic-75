import re
import shutil
import subprocess
import tempfile
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest import mock

import practice

STARTED = time.monotonic()


def solve(name):
    with tempfile.TemporaryDirectory() as home:
        desk = Path(home) / name
        practice.start(name, desk)
        starter = practice.check(name, desk)
        parts = []
        for _ in practice.load(name)["parts"]:
            for folder in ("2", "3", "solution"):
                if (practice.PROBLEMS / name / folder).is_dir():
                    shutil.copytree(practice.PROBLEMS / name / folder, desk, dirs_exist_ok=True)
            part = practice.current(desk)
            parts.append((part, [r["name"] for r in practice.check(name, desk) if not r["ok"]]))
        return starter, parts, (desk / "TASK.md").read_text(encoding="utf-8")


class Practice(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ThreadPoolExecutor(4) as pool:
            cls.runs = dict(zip(practice.names(), pool.map(solve, practice.names())))

    def test_every_starter_fails(self):
        for name, (starter, _, _) in self.runs.items():
            with self.subTest(name):
                self.assertTrue(any(not r["ok"] for r in starter))

    def test_every_solution_passes_and_opens_each_part(self):
        for name, (_, parts, _) in self.runs.items():
            with self.subTest(name):
                self.assertEqual(parts, [(n, []) for n in range(1, len(practice.load(name)["parts"]) + 1)])

    def test_the_task_grows_with_each_part(self):
        for name, (_, _, task) in self.runs.items():
            with self.subTest(name):
                for part in practice.load(name)["parts"]:
                    self.assertIn(part["summary"], task)

    def test_starting_twice_keeps_your_work(self):
        with tempfile.TemporaryDirectory() as home:
            desk = Path(home) / "cache"
            practice.start("cache", desk)
            with self.assertRaises(SystemExit):
                practice.start("cache", desk)

    def test_your_own_files_do_not_slow_the_tests_down(self):
        with tempfile.TemporaryDirectory() as home:
            desk = Path(home) / "cards"
            practice.start("cards", desk)
            shutil.copytree(practice.PROBLEMS / "cards" / "solution", desk, dirs_exist_ok=True)
            (desk / "scratch.py").write_text("import time\ntime.sleep(5)\n", encoding="utf-8")
            self.assertTrue(all(r["ok"] for r in practice.check("cards", desk)))

    def test_your_agent_opens_in_the_practice_folder(self):
        for system, opener in (("darwin", "open"), ("linux", "xterm")):
            with self.subTest(system), tempfile.TemporaryDirectory() as home:
                desk = Path(home) / "it's here"
                desk.mkdir()
                launch = mock.Mock()
                with mock.patch.multiple(practice, which=lambda name: name in (opener, "pwd"), launch=launch):
                    self.assertTrue(practice.open_agent("pwd", desk, system))
                command = launch.call_args.args[0]
                self.assertEqual(command[0], opener)
                run = subprocess.run([command[-1]], capture_output=True, text=True)
                self.assertIn("it's here", run.stdout)
                self.assertEqual(list(desk.iterdir()), [])

    def test_says_when_your_agent_cannot_be_opened(self):
        with mock.patch.object(practice, "launch"):
            with mock.patch.object(practice, "which", lambda name: name == "open"):
                self.assertFalse(practice.open_agent("claude", Path("."), "darwin"))
            with mock.patch.object(practice, "which", lambda name: None):
                self.assertFalse(practice.open_agent("pwd", Path("."), "linux"))

    def test_the_desk_never_holds_the_answers(self):
        with tempfile.TemporaryDirectory() as home:
            for name in practice.names():
                desk = Path(home) / name
                practice.start(name, desk)
                found = {p.name for p in desk.rglob("*")}
                self.assertFalse(found & {"solution", "hidden_tests.py", "problem.json"})

    def test_every_problem_can_be_read_on_github(self):
        for name in practice.names():
            with self.subTest(name):
                page = (practice.PROBLEMS / name / "README.md").read_text(encoding="utf-8")
                self.assertEqual(page, practice.page(name), "Run python3 practice.py pages")

    def test_every_problem_ends_with_questions(self):
        for name in practice.names():
            with self.subTest(name):
                questions = practice.load(name)["questions"]
                self.assertEqual(len(questions), 3)
                self.assertTrue(all(q.endswith("?") or "." in q for q in questions))

    def test_solving_a_problem_asks_you_about_it(self):
        with tempfile.TemporaryDirectory() as home:
            desk = Path(home) / "maze"
            practice.start("maze", desk)
            self.assertNotIn("Then answer these", (desk / "TASK.md").read_text(encoding="utf-8"))
            self.assertIn(practice.load("maze")["questions"][0], practice.finished("maze"))

    def test_the_readme_lists_every_problem_as_it_is(self):
        readme = (practice.ROOT / "README.md").read_text(encoding="utf-8")
        self.assertLess(readme.index("## Problems"), readme.index("## How to practice"))
        for name in practice.names():
            problem = practice.load(name)
            row = f"| [{problem['title']}](problems/{name}) | {problem['about']} | {problem['kind']} | {problem['level']} | {practice.sources(name)} |"
            self.assertIn(row, readme)

    def test_every_problem_says_where_it_comes_from(self):
        for name in practice.names():
            with self.subTest(name):
                sources = practice.load(name)["sources"]
                self.assertTrue(sources)
                self.assertTrue(all(s["company"] and s["link"].startswith("https://") for s in sources))
                self.assertIn(practice.sources(name), practice.page(name))

    def test_links_inside_the_repo_work(self):
        for page in practice.ROOT.rglob("*.md"):
            text = page.read_text(encoding="utf-8")
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", text) + re.findall(r'(?:src|srcset)="(?!https?:)([^"]+)"', text):
                with self.subTest(page=page.name, link=link):
                    self.assertTrue((page.parent / link).exists())

    def test_the_interviewer_knows_what_to_do(self):
        guide = (practice.ROOT / "INTERVIEW.md").read_text(encoding="utf-8")
        for command in ("practice.py start", "practice.py open", "practice.py check", "## The next problem"):
            self.assertIn(command, guide)
        self.assertIn("INTERVIEW.md", (practice.ROOT / "README.md").read_text(encoding="utf-8"))
        for name in practice.names():
            self.assertIn(practice.prompt(name), practice.page(name))

    def test_the_prompt_fits_on_the_page(self):
        for name in practice.names():
            self.assertLess(max(map(len, practice.prompt(name).splitlines())), 60)
        self.assertIn(practice.prompt(), (practice.ROOT / "README.md").read_text(encoding="utf-8"))

    def test_more_work_is_called_a_follow_up(self):
        for name, (_, _, task) in self.runs.items():
            with self.subTest(name):
                self.assertIn("## Follow-up 1", task)
                self.assertNotIn("## Part", task)

    def test_there_are_three_kinds_of_problems(self):
        kinds = {name: practice.load(name)["kind"] for name in practice.names()}
        self.assertEqual(set(kinds.values()), {"Build", "Fix", "Review"})
        for page in ("README.md", "INTERVIEW.md", "CONTRIBUTING.md"):
            text = (practice.ROOT / page).read_text(encoding="utf-8")
            for kind in set(kinds.values()):
                with self.subTest(page=page, kind=kind):
                    self.assertIn(f"**{kind}:**", text)
        for name, kind in kinds.items():
            self.assertIn(f"\n{kind} · ", practice.page(name))

    def test_a_review_shows_exactly_what_changed(self):
        for name in practice.names():
            if practice.load(name)["kind"] != "Review":
                continue
            with self.subTest(name), tempfile.TemporaryDirectory() as home:
                desk = Path(home) / name
                practice.start(name, desk)
                undo = ["git", "apply", "-R", "--check", "change.diff"]
                run = subprocess.run(undo, cwd=desk, capture_output=True, text=True)
                self.assertEqual(run.returncode, 0, run.stderr)

    def test_every_company_has_its_whole_interview_and_a_source(self):
        text = (practice.ROOT / "COMPANIES.md").read_text(encoding="utf-8")
        readme = (practice.ROOT / "README.md").read_text(encoding="utf-8")
        sections = re.split(r"^### ", text, flags=re.M)[1:]
        self.assertGreater(len(sections), 10)
        for section in sections:
            company = section.splitlines()[0]
            with self.subTest(company):
                self.assertRegex(section, r"\*\*Source:\*\* .*https://")
                self.assertRegex(section, r"\*\*AI:\*\* ")
                self.assertIn(f"| [{company}](COMPANIES.md#{company.lower().replace(' ', '-')}) |", readme)

    def test_the_license_is_there(self):
        self.assertIn("MIT License", (practice.ROOT / "LICENSE").read_text(encoding="utf-8"))

    def test_z_everything_runs_in_under_a_minute(self):
        self.assertLess(time.monotonic() - STARTED, 60)


if __name__ == "__main__":
    unittest.main()
