import journal
import worker

TRIES = 3


class JobError(Exception):
    pass


def order(jobs):
    """Return the names of the jobs in the order they should run."""
    result, left = [], list(jobs)
    while left:
        job = next((job for job in left if all(name in result for name in job["after"])), None)
        if job is None:
            raise JobError("these jobs can never all run")
        left.remove(job)
        result.append(job["name"])
    return result


def run(jobs, night):
    """Run the jobs of a night, or the rest of them after a restart, and return what happened to each."""
    by_name, result = {job["name"]: job for job in jobs}, {}
    for name in order(jobs):
        job = by_name[name]
        if any(result[needed] != "done" for needed in job["after"]):
            result[name] = "skipped"
        else:
            result[name] = finish(job, night)
    return result


def finish(job, night):
    name = job["name"]
    states = [state for when, who, state in journal.entries() if (when, who) == (night, name)]
    tries = states.count("started")
    if states and states[-1] == "started" and not job.get("repeatable"):
        return "failed"
    if "done" in states:
        return "done"
    while tries < TRIES:
        tries += 1
        journal.append((night, name, "started"))
        try:
            worker.run(name)
        except worker.Failed:
            journal.append((night, name, "failed"))
        else:
            journal.append((night, name, "done"))
            return "done"
    return "failed"
