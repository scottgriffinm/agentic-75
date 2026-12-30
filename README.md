# Agentic 75

The interview questions to practice when you're allowed to use an AI agent.

More companies now let you use an AI agent in the coding interview. This is one place to practice for that: the best problems we can find, whoever wrote them.

**10 of 75 chosen so far.** [Help pick the rest.](#help-make-the-75)

## Try one

You need Python 3 on a Mac or Linux, and any coding agent.

```bash
git clone https://github.com/scottgriffinm/agentic-75
cd agentic-75
python3 practice.py start cache
```

Open your agent in the new folder and give it `TASK.md`, or better, read it yourself first. When you think you're done:

```bash
python3 practice.py check cache
```

The hidden tests check things the task only hints at. Pass them and the next part opens. Each problem's folder has a solution to all three parts.

## The list

| Problem | What's wrong | Level |
| --- | --- | --- |
| [Maze Solver](problems/maze) | A robot takes the long way out of a maze. | Easy |
| [Split Expenses](problems/expenses) | Friends leave a trip owing the wrong amounts. | Easy |
| [Cache](problems/cache) | A weather app shows yesterday's forecast. | Easy |
| [Partial Refunds](problems/refunds) | A shop keeps refunding customers twice. | Medium |
| [Product Search](problems/search) | A search for shoes shows socks first. | Medium |
| [Rate Limiter](problems/limiter) | One user slows a website down for everyone. | Medium |
| [Friend Suggestions](problems/friends) | A social app suggests people you blocked. | Medium |
| [Seat Booking](problems/seats) | A cinema sold the same seat to two people. | Hard |
| [Transaction Rules](problems/rules) | A bank lets stolen cards through. | Hard |
| [Job Scheduler](problems/jobs) | Nightly jobs run in the wrong order. | Hard |

## Where the rest could come from

Other people have already made good practice. We're trying these, and the best problems will be linked in the list with credit to the people who made them.

- [AI Coding Interview Practice](https://github.com/azizu06/ai-coding-interview-practice): ten timed problems with planted bugs
- [AI-Round](https://github.com/harshvani01/AI-round): fifteen exercises, including reviewing an agent's pull requests
- [AI-Assisted OA Practice](https://github.com/Anirudhpahwa/ai-assisted-oa-practice): ten small apps to debug
- [AI-Enabled Coding Interviews](https://github.com/xirothedev/ai-coding-interviews): thirty cases built on real open source projects
- [Interviewly](https://github.com/yashvikram30/interviewly): broken programs to fix in your browser
- [AI-Assisted Software Engineering Interview Practice](https://github.com/ehuerta6/bloomberg-interview-practice): reviews, bug reports and system design
- [AI-Assisted Coding Interview Practice](https://github.com/Andy2887/ai-assisted-interview-practice): five web apps to fix or extend
- [Agentic Katas](https://github.com/vanonselenp/agentic-katas): bigger projects to build with an agent
- [Arboretum](https://github.com/IVIR3zaM/Arboretum): bugs the tests can't see
- [Vibe Coding Interview Notes](https://github.com/SihaoLiu/vibe-agentic-interview-notes): questions to talk through

## Help make the 75

[Open an issue](../../issues/new/choose) with a problem, half an idea, or a time an agent got something wrong and you caught it. A few sentences is enough. Tell us if a problem here is bad, too.

A good problem:

- looks like real work
- can't be solved by pasting it into an agent
- has an answer that tests or a careful person can check
- isn't a company's private interview question

Everyone whose idea is used gets credited.

## License

[MIT](LICENSE), and so is anything you contribute. Anyone can use these problems, including in things they sell. I'm making a paid practice app that uses them.
