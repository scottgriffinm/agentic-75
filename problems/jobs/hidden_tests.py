import inspect
import sys


def jobs(*lines, repeatable=()):
    """Turn lines such as "clean: load" into jobs."""
    parts = [line.split(":") for line in lines]
    return [{"name": name, "after": after.split(), **({"repeatable": True} if name in repeatable else {})} for name, after in parts]


def run(list_of_jobs, night="monday"):
    needs_night = len(inspect.signature(scheduler.run).parameters) > 1
    return scheduler.run(list_of_jobs, night) if needs_night else scheduler.run(list_of_jobs)


def restart_and_run(list_of_jobs, night="monday"):
    """Run until the computer restarts, and return what the next run says and which jobs it ran."""
    global scheduler
    try:
        run(list_of_jobs, night)
        return None, None
    except worker.Restarted:
        pass
    worker.ran.clear()
    sys.modules.pop("scheduler")
    scheduler = __import__("scheduler")
    return run(list_of_jobs, night), list(worker.ran)


def impossible(*lines):
    try:
        scheduler.order(jobs(*lines))
    except scheduler.JobError:
        return True


NIGHT = ["load:", "clean: load", "report: clean", "mail:"]


@check(1, "Order")
def a_long_chain():
    return scheduler.order(jobs("report: clean", "clean: load", "load:")) == ["load", "clean", "report"]


@check(1, "Order")
def a_job_that_needs_several():
    return scheduler.order(jobs("sum: a b", "b: a", "a: c", "c:")) == ["c", "a", "b", "sum"]


@check(1, "Order")
def the_first_in_the_list_goes_first():
    return scheduler.order(jobs("a:", "b: a", "c:", "d: a", "e:")) == ["a", "b", "c", "d", "e"]


@check(1, "Order")
def an_earlier_job_goes_as_soon_as_it_can():
    return scheduler.order(jobs("late: b", "a:", "b:", "c:")) == ["a", "b", "late", "c"]


@check(1, "Impossible jobs")
def jobs_that_wait_for_each_other():
    return impossible("a: c", "b: a", "c: b", "d:") and impossible("a: a")


@check(1, "Impossible jobs")
def a_job_that_does_not_exist():
    return impossible("a:", "b: missing")


@check(2, "Running")
def runs_every_job_in_order():
    return run(jobs(*NIGHT)) == dict.fromkeys(["load", "clean", "report", "mail"], "done") and worker.ran == ["load", "clean", "report", "mail"]


@check(2, "Running")
def runs_nothing_when_the_jobs_are_impossible():
    try:
        run(jobs("a:", "b: c", "c: b"))
    except scheduler.JobError:
        return worker.ran == []


@check(2, "Failed jobs")
def tries_three_times():
    worker.fail("load", 2)
    return run(jobs("load:")) == {"load": "done"} and worker.ran == ["load"] * 3


@check(2, "Failed jobs")
def gives_up_after_three():
    worker.fail("load", 9)
    return run(jobs("load:")) == {"load": "failed"} and worker.ran == ["load"] * 3


@check(2, "Failed jobs")
def skips_everything_that_needs_it():
    worker.fail("load", 9)
    return run(jobs(*NIGHT)) == {"load": "failed", "clean": "skipped", "report": "skipped", "mail": "done"} and "report" not in worker.ran


@check(3, "Restart")
def finished_jobs_do_not_run_again():
    worker.restart_during("clean")
    result, ran = restart_and_run(jobs(*NIGHT, repeatable=["clean"]))
    return ran == ["clean", "report", "mail"] and set(result.values()) == {"done"}


@check(3, "Restart")
def a_job_that_was_cut_off_does_not_run_twice():
    worker.restart_during("clean")
    result, ran = restart_and_run(jobs(*NIGHT))
    return ran == ["mail"] and result == {"load": "done", "clean": "failed", "report": "skipped", "mail": "done"}


@check(3, "Restart")
def a_job_that_failed_before_is_still_failed():
    worker.fail("load", 3)
    worker.restart_during("mail")
    result, ran = restart_and_run(jobs(*NIGHT, repeatable=["mail"]))
    return ran == ["mail"] and result["load"] == "failed" and result["clean"] == "skipped"


@check(3, "Restart")
def tries_before_the_restart_count():
    worker.restart_during("load")
    worker.fail("load", 9)
    result, ran = restart_and_run(jobs("load:", repeatable=["load"]))
    return ran == ["load"] * 2 and result == {"load": "failed"}


@check(3, "Nights")
def the_next_night_starts_again():
    run(jobs(*NIGHT))
    worker.ran.clear()
    return run(jobs(*NIGHT), "tuesday")["report"] == "done" and len(worker.ran) == 4


@check(3, "Nights")
def the_same_night_is_already_finished():
    run(jobs(*NIGHT))
    worker.ran.clear()
    return set(run(jobs(*NIGHT)).values()) == {"done"} and worker.ran == []


@check(3, "Nights")
def a_restart_last_night_changes_nothing_tonight():
    worker.restart_during("load")
    try:
        run(jobs("load:"))
    except worker.Restarted:
        pass
    return run(jobs("load:"), "tuesday") == {"load": "done"}
