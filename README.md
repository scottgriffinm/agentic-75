# Agentic 75

**Curated list of top agentic engineering interview questions to save your time.**

Like the Blind 75, for interviews where you work with an AI agent. The first 10 are here, and the list is growing to 75 with [your help](#help-pick-the-rest).

[The list](#the-list) · [How to practice](#how-to-practice) · [Why now](#why-now) · [How companies run it](#how-companies-run-it) · [What they look for](#what-they-look-for) · [More practice](#more-good-practice) · [Help](#help-pick-the-rest) · [Questions](#questions)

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

Each one starts with a bug, then adds a feature, then adds something that fights with what you built. They're written for this list and aren't any company's real questions.

## How to practice

You can read every problem right here. To solve one, you need Python 3 on a Mac or Linux, and any coding agent.

```bash
git clone https://github.com/scottgriffinm/agentic-75
cd agentic-75
python3 practice.py start cache
```

Open your agent in the new folder. Read `TASK.md` yourself before you ask for anything. When you think you're done:

```bash
python3 practice.py check cache
```

The hidden tests check things the task only hints at. Pass them and the next part opens.

**Passing isn't the goal.** A strong agent can pass many of these from the task alone. An interviewer is watching you, so practice that part: say what you expect before the agent answers, find what it missed, and answer the questions at the end out loud, without it.

## Why now

Companies with a coding round where you can use AI, by when each was first seen in public:

```mermaid
%%{init: {"xyChart": {"width": 700, "height": 260}, "themeVariables": {"xyChart": {"plotColorPalette": "#2f6feb"}}}}%%
xychart-beta
    x-axis ["Jun 2025", "Sep 2025", "Dec 2025", "Mar 2026", "Jun 2026", "Sep 2026", "Dec 2026"]
    y-axis "Companies" 0 --> 25
    bar [2, 4, 8, 13, 18, 23, 24]
```

Counted from [Nyrion's list](https://nyrion.ai/research/ai-coding-interviews-2026). They sell interview practice, and it only includes companies they found.

- **Google** is [piloting interviews with Gemini](https://finance.yahoo.com/sectors/technology/articles/asking-kid-math-test-without-151500986.html), and a spokesperson confirmed it to Business Insider in 2026.
- **Meta** [told employees](https://www.404media.co/meta-is-going-to-let-job-candidates-use-ai-during-coding-tests/) in July 2025 that some candidates would get an AI assistant.
- **Hiring teams are split.** In [CoderPad's 2026 survey](https://coderpad.io/survey-reports/coderpad-state-of-tech-hiring-2026/), 46% allow AI in interviews, 34% don't, and 20% decide case by case.

I couldn't find one good list to practice for this, just good problems scattered everywhere. So I'm collecting them here. I'm not the expert. I'm hoping you are.

## How companies run it

Only what companies have written themselves. Formats change, so ask your recruiter.

| Company | What you do | Date |
| --- | --- | --- |
| [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era) | Start from a weak solution, find what's wrong with it and build something better for a real user | Nov 2026 |
| [Jane Street](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | Trying new campus rounds on design, checking code and using LLMs. Most rounds are still without AI | Nov 2026 |
| [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/) | Explain old code, question an incomplete spec, get a codebase ready for agents and review an agent's work | Sep 2026 |
| [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents) | Design a system in 45 minutes, build it in two hours with any AI model, then demo it. The phone screen is without AI | Jul 2026 |
| [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world) | Realistic tasks with several steps, such as exploring a small repo or extending a service. You're told in advance which rounds use AI | Jul 2026 |
| [Sierra](https://sierra.ai/blog/the-ai-native-interview) | Plan a product with the interviewer, build it in two hours with your own tools, then walk through it | Apr 2026 |
| [Anthropic](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations) | A performance engineering take-home where AI is allowed. Other take-homes are without AI unless they say so | Jan 2026 |
| [Canva](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) | Solve a big, vague, realistic problem with your own AI tools | Jun 2025 |

Know another one? [Add it.](https://github.com/scottgriffinm/agentic-75/issues/new/choose)

## What they look for

The same things come up again and again in those posts:

1. **You understand the problem first.** You ask about what's missing before you hand anything to the agent.
2. **You split up the work.** The agent gets clear pieces, and the plan stays yours.
3. **You check it.** You run it early, try the awkward cases and don't trust work because it looks finished.
4. **You catch mistakes.** You notice when the agent is confidently wrong, and you push back.
5. **You can explain it.** Every line you keep is yours, whoever typed it.

## More good practice

Other people got here first and made good things. The best problems from these can join the list, linked and credited to the people who made them.

- [AI Coding Interview Practice](https://github.com/azizu06/ai-coding-interview-practice): ten timed problems, and a prompt that turns your agent into the interviewer
- [AI-Round](https://github.com/harshvani01/AI-round): fifteen exercises, including reviewing an agent's pull requests
- [AI-Assisted OA Practice](https://github.com/Anirudhpahwa/ai-assisted-oa-practice): ten small apps to debug
- [AI-Enabled Coding Interviews](https://github.com/xirothedev/ai-coding-interviews): thirty cases built on real open source projects
- [ai-round](https://github.com/ozr0013/ai-round): timed rounds in codebases you've never seen
- [interviewbench](https://github.com/Samiur-UTI/interviewbench): tasks in three stages, with a rubric and a grader
- [Interviewly](https://github.com/yashvikram30/interviewly): broken programs to fix in your browser
- [AI-assisted coding interview practice](https://github.com/502john/ai-interview): mock interviews run by Claude Code
- [CodeSpar](https://github.com/simon-hv/CodeSpar): makes a practice round from a job offer
- [AI-Assisted Software Engineering Interview Practice](https://github.com/ehuerta6/bloomberg-interview-practice): reviews, bug reports and system design
- [AI-Assisted Coding Interview Practice](https://github.com/Andy2887/ai-assisted-interview-practice): five web apps to fix or extend
- [AI-Assisted Coding Interview Mocks](https://github.com/Kadivendi/ai-coding-interview-mocks): three Java codebases to read and fix
- [Agentic Katas](https://github.com/vanonselenp/agentic-katas): bigger projects to build with an agent
- [Arboretum](https://github.com/IVIR3zaM/Arboretum): bugs the tests can't see
- [Vibe Coding Interview Notes](https://github.com/SihaoLiu/vibe-agentic-interview-notes): questions to talk through

## Help pick the rest

You don't need to write any code. Each of these takes about a minute:

- **[Suggest a problem](https://github.com/scottgriffinm/agentic-75/issues/new?template=idea.yml).** Half an idea is fine. So is a link, or a time an agent got something wrong and you caught it.
- **[Add a company](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml).** Link to where they describe their interview.
- **[Say what's wrong](https://github.com/scottgriffinm/agentic-75/issues/new).** A problem that's unfair, boring or too easy shouldn't be in the 75.

A problem belongs on the list when it looks like real work, takes judgment as well as code, and can be checked. We never use a company's private questions.

Everyone whose idea is used is credited. To write a problem yourself, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Questions

**Won't the next AI models have seen these?** Probably, and the solutions are public anyway. That would ruin a benchmark, but here you're the one practicing, not the model. We'll keep updating the problems and swapping out the ones that go stale.

**Who decides what's in the 75?** I do for now, in the open, and anyone can argue with it in the issues. I'd like that to become a group of people who run these interviews.

**Is this official?** No. No company here has endorsed it.

**What's in it for you?** I'm also making a paid practice app that uses these problems. The list stays free either way.

**Can I use these to interview people?** Yes, but give them a twist first, so nobody has seen your version. Have an agent plant a new bug:

> Add one realistic bug to this code, the kind a good engineer could miss in review. Don't add comments or hints. Then write a test that fails because of it and passes without it, and show the test only to me.

Run the test yourself before you use it, because agents sometimes plant a bug that isn't one.

## License

[MIT](LICENSE), and so is anything you contribute. Anyone can use it, including in things they sell.
