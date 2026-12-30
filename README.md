# Agentic 75

**Curated list of top agentic engineering interview questions to save your time.**

Like the [Blind 75](https://www.teamblind.com/post/New-Year-Gift---Curated-List-of-Top-75-LeetCode-Questions-to-Save-Your-Time-OaM1orEU), but for interviews where you use an AI agent. 10 problems so far. [Suggest one.](https://github.com/scottgriffinm/agentic-75/issues/new?template=idea.yml)

[Problems](#problems) · [How to practice](#how-to-practice) · [How companies run agentic interviews](#how-companies-run-agentic-interviews) · [What companies look for](#what-companies-look-for) · [Key numbers](#key-numbers) · [Other great repos](#other-great-repos) · [Contributing and questions](#contributing-and-questions)

## Problems

| Level | Problem | Topic |
| --- | --- | --- |
| 🟢 Easy | [Maze Solver](problems/maze) | Graph search |
| 🟢 Easy | [Split Expenses](problems/expenses) | Money and rounding |
| 🟢 Easy | [Cache](problems/cache) | Caching |
| 🟡 Medium | [Partial Refunds](problems/refunds) | Payments |
| 🟡 Medium | [Product Search](problems/search) | Search ranking |
| 🟡 Medium | [Rate Limiter](problems/limiter) | Distributed systems |
| 🟡 Medium | [Friend Suggestions](problems/friends) | Privacy |
| 🔴 Hard | [Seat Booking](problems/seats) | Concurrency |
| 🔴 Hard | [Transaction Rules](problems/rules) | Fraud detection |
| 🔴 Hard | [Job Scheduler](problems/jobs) | Scheduling |

Each problem has three parts. In Cache, for example, you fix an app that shows old forecasts, limit how much it saves, then keep it working when the weather service goes down.

## How to practice

You need Python 3 on a Mac or Linux, and a coding agent such as Claude Code, Codex or Cursor.

```bash
git clone https://github.com/scottgriffinm/agentic-75
cd agentic-75
python3 practice.py start cache
```

This makes a new folder with the code and the first task. Open your agent there and solve it together. Then run the hidden tests:

```bash
python3 practice.py check cache
```

When they pass, you get the next part. After the last one, you get the questions an interviewer might ask. Answer them without your agent.

## How companies run agentic interviews

| Company | Interview format | Published |
| --- | --- | --- |
| [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era) | Start from a weak solution, find what's wrong with it and build something better for a real user | Nov 2026 |
| [Jane Street](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | Trying new campus rounds on design, checking code and using LLMs. Most rounds are still without AI | Nov 2026 |
| [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/) | Explain old code, question an incomplete spec, get a codebase ready for agents and review an agent's work | Sep 2026 |
| [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents) | Design a system in 45 minutes, build it in two hours with any AI model, then demo it. The phone screen is without AI | Jul 2026 |
| [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world) | Realistic tasks with several steps, such as exploring a small repo or extending a service. You're told in advance which rounds use AI | Jul 2026 |
| [Sierra](https://sierra.ai/blog/the-ai-native-interview) | Plan a product with the interviewer, build it in two hours with your own tools, then walk through it | Apr 2026 |
| [Anthropic](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations) | A performance engineering take-home where AI is allowed. Other take-homes are without AI unless they say so | Jan 2026 |
| [Canva](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) | Solve a big, vague, realistic problem with your own AI tools | Jun 2025 |

Is your company missing? [Add it.](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml)

## What companies look for

From what they've published about scoring these interviews:

| What they look for | Who says so |
| --- | --- |
| Understanding the problem and asking questions before building | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Giving the agent clear direction | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Testing the agent's work and catching its mistakes | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Explaining the code and the decisions behind it | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Sierra](https://sierra.ai/blog/the-ai-native-interview), [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Choosing what to build and what to leave out | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [Sierra](https://sierra.ai/blog/the-ai-native-interview) |

## Key numbers

| | |
| --- | --- |
| **24 companies** | have an AI coding round, up from 2 in June 2025 ([Nyrion](https://nyrion.ai/research/ai-coding-interviews-2026)) |
| **46%** | of hiring teams allow AI in interviews, and 34% ban it ([CoderPad](https://coderpad.io/survey-reports/coderpad-state-of-tech-hiring-2026/)) |
| **#1 signal** | recruiters look for when AI is allowed: catching and fixing its mistakes ([CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/)) |

## Other great repos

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

## Contributing and questions

[Suggest a problem](https://github.com/scottgriffinm/agentic-75/issues/new?template=idea.yml), [add a company](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml) or [ask a question](https://github.com/scottgriffinm/agentic-75/issues/new). A rough idea is enough, and you'll be credited. Only share interview questions you're allowed to share. To write a problem yourself, see [CONTRIBUTING.md](CONTRIBUTING.md).

**Can't an agent just solve these?** Often, yes. In the interview you also have to explain the code and catch what the agent got wrong.

**Won't new models be trained on these?** Probably, so we'll keep updating them. If you use one to interview someone, have an agent plant a new bug or change a requirement first.

**Who made this?** [Scott Griffin](https://github.com/scottgriffinm), who is also making a paid practice app with these problems. This list stays free under the [MIT license](LICENSE).
