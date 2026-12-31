# Job Scheduler

Fix · Hard · [All problems](../../README.md#problems)

Inspired by: [OpenAI](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/openai/README.md)

Every night a company runs a list of jobs, and some of them start before the jobs they need. Direct your agent to find out why and fix it.

- A job can only run after every job in its "after" list.
- When several jobs could run next, take the one that comes first in the list.
- Raise JobError when the jobs can never all run.

For example:

- report after clean, clean after load, load → load, clean, report
- a after b, b after a → JobError

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Job Scheduler.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Carry on when a job fails</summary>

Now the scheduler has to run the jobs too. Add run(jobs), which calls worker.run(name) from the new file worker.py for each job. Return what happened to every job, such as {"load": "done"}.

- worker.run(name) raises Failed when a job fails. Try a job three times at most, and then call it failed.
- Jobs that need a failed or skipped job can’t run, so call them skipped.
- One failed job shouldn’t stop the jobs that don’t need it.

For example:

- load fails three times, clean needs load, mail needs nothing → load failed, clean skipped, mail done

</details>

<details>
<summary>Follow-up 2: Survive a restart</summary>

The computer sometimes restarts in the middle of the night and forgets everything except what is in the new file journal.py. Change run to run(jobs, night), and call it again after a restart to finish the night.

- A job that is done shouldn’t run again that night, but every night starts from the beginning.
- Nobody knows how much a job did before the restart. Only run it again when it has "repeatable": True, and call it failed otherwise.
- Tries from before the restart still count.

For example:

- a restart while clean runs, after load was done → load isn’t run again
- the same jobs on the next night → all of them run

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- The computer restarts right after a job finishes, but before you write it down. What happens?
- Why is it dangerous to run a job again when you don't know whether it finished?
- How would you test a restart without restarting anything?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
