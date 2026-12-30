import unittest

from scheduler import order


class OrderTests(unittest.TestCase):
    def test_one_job_after_another(self):
        jobs = [{"name": "clean", "after": ["load"]}, {"name": "load", "after": []}]
        self.assertEqual(order(jobs), ["load", "clean"])

    def test_jobs_that_need_nothing_keep_their_order(self):
        jobs = [{"name": "mail", "after": []}, {"name": "backup", "after": []}]
        self.assertEqual(order(jobs), ["mail", "backup"])

    def test_no_jobs(self):
        self.assertEqual(order([]), [])
