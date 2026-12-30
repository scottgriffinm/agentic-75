class JobError(Exception):
    pass


def order(jobs):
    """Return the names of the jobs in the order they should run.

    jobs = [
        {"name": "load", "after": []},
        {"name": "clean", "after": ["load"]},
    ]
    """
    return [job["name"] for job in sorted(jobs, key=lambda job: len(job["after"]))]
