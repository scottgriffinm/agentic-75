import json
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

    def test_the_readme_counts_and_links_every_problem(self):
        readme = (practice.ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"**{len(practice.names())} of 75", readme)
        for name in practice.names():
            self.assertIn(f"](problems/{name})", readme)

    def test_the_license_is_there(self):
        self.assertIn("MIT License", (practice.ROOT / "LICENSE").read_text(encoding="utf-8"))

    def test_z_everything_runs_in_under_a_minute(self):
        self.assertLess(time.monotonic() - STARTED, 60)


if __name__ == "__main__":
    unittest.main()
