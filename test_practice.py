import re
import shutil
import tempfile
import time
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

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
                self.assertEqual(parts, [(1, []), (2, []), (3, [])])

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
        self.assertIn(f"{len(practice.names())} problems so far", readme)
        self.assertLess(readme.index("## Problems"), readme.index("## How to practice"))
        for name in practice.names():
            problem = practice.load(name)
            row = f"| [{problem['title']}](problems/{name}) | {problem['about']} | {problem['level']} |"
            self.assertIn(row, readme)

    def test_links_inside_the_repo_work(self):
        for page in practice.ROOT.rglob("*.md"):
            text = page.read_text(encoding="utf-8")
            for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", text) + re.findall(r'(?:src|srcset)="(?!https?:)([^"]+)"', text):
                with self.subTest(page=page.name, link=link):
                    self.assertTrue((page.parent / link).exists())

    def test_the_interviewer_knows_what_to_do(self):
        guide = (practice.ROOT / "INTERVIEW.md").read_text(encoding="utf-8")
        for command in ("practice.py start", "practice.py check", "## The next problem"):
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

    def test_the_license_is_there(self):
        self.assertIn("MIT License", (practice.ROOT / "LICENSE").read_text(encoding="utf-8"))

    def test_z_everything_runs_in_under_a_minute(self):
        self.assertLess(time.monotonic() - STARTED, 60)


if __name__ == "__main__":
    unittest.main()
