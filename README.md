# Agentic 75

**Curated list of top agentic engineering interview questions to save you time.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/interview-dark.svg">
  <img src="images/interview-light.svg" alt="How an agentic interview works: the interviewer gives you a task and follow-ups, you direct your AI agent, and the agent changes the code. You test the code, then the interviewer reviews it.">
</picture>

Like the [Blind 75](https://www.teamblind.com/post/New-Year-Gift---Curated-List-of-Top-75-LeetCode-Questions-to-Save-Your-Time-OaM1orEU), but for interviews where you use an AI agent. There are 10 problems so far, and we'd love [your ideas](#contributing) for the rest.

## Table of contents

- [Problems](#problems)
- [How to practice](#how-to-practice)
- [Interview formats](#interview-formats)
- [Skills companies look for](#skills-companies-look-for)
- [Trend](#trend)
- [Related](#related)
- [Contributing](#contributing)

## Problems

| Problem | Difficulty |
| :--- | :--- |
| [Maze Solver](problems/maze) | Easy |
| [Split Expenses](problems/expenses) | Easy |
| [Cache](problems/cache) | Easy |
| [Partial Refunds](problems/refunds) | Medium |
| [Product Search](problems/search) | Medium |
| [Rate Limiter](problems/limiter) | Medium |
| [Friend Suggestions](problems/friends) | Medium |
| [Seat Booking](problems/seats) | Hard |
| [Transaction Rules](problems/rules) | Hard |
| [Job Scheduler](problems/jobs) | Hard |

## How to practice

Paste this into Claude Code, Codex, Cursor or any other coding agent:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Cache.
Follow INTERVIEW.md.
```

Your agent becomes the interviewer. It sets up the problem, answers your questions, gives you follow-ups and tells you how you did. You solve the problem with a second agent in another window.

You can use any problem from the list. The starting code is in Python.

## Interview formats

How companies describe their own agentic interviews:

| Company | Interview format | Published |
| :--- | :--- | :--- |
| [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era) | Start from a weak solution, find what's wrong with it and build something better for a real user | Nov 2026 |
| [Jane Street](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | Trying new campus rounds on design, checking code and using LLMs. Most rounds are still without AI | Nov 2026 |
| [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/) | Explain old code, question an incomplete spec, get a codebase ready for agents and review an agent's work | Sep 2026 |
| [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents) | Design a system in 45 minutes, build it in two hours with any AI model, then demo it. The phone screen is without AI | Jul 2026 |
| [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world) | Realistic tasks with several steps, such as exploring a small repo or extending a service. You're told in advance which rounds use AI | Jul 2026 |
| [Sierra](https://sierra.ai/blog/the-ai-native-interview) | Plan a product with the interviewer, build it in two hours with your own tools, then walk through it | Apr 2026 |
| [Anthropic](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations) | A performance engineering take-home where AI is allowed. Other take-homes are without AI unless they say so | Jan 2026 |
| [Canva](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) | Solve a big, vague, realistic problem with your own AI tools | Jun 2025 |

Is your company missing? [Add it here](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml).

## Skills companies look for

| Skill | Sources |
| :--- | :--- |
| Understanding the problem and asking questions before building | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Giving the agent clear direction | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Testing the agent's work and catching its mistakes | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Explaining the code and the decisions behind it | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Sierra](https://sierra.ai/blog/the-ai-native-interview), [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Choosing what to build and what to leave out | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [Sierra](https://sierra.ai/blog/the-ai-native-interview) |

## Trend

Companies known to have a coding round where you can use AI:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/trend-dark.svg">
  <img src="images/trend-light.svg" alt="Companies with an AI coding round grew from 2 in June 2025 to 24 in December 2026">
</picture>

Source: [Nyrion](https://nyrion.ai/research/ai-coding-interviews-2026), which sells interview practice. In [CoderPad's 2026 survey](https://coderpad.io/survey-reports/coderpad-state-of-tech-hiring-2026/), 46% of hiring teams allowed AI in interviews and 34% didn't.

## Related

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

## Contributing

Everyone is welcome, and you don't need to write code:

- [Suggest a problem](https://github.com/scottgriffinm/agentic-75/issues/new?template=idea.yml). A rough idea is enough.
- [Add your company's interview format](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml)
- [Ask a question or report a mistake](https://github.com/scottgriffinm/agentic-75/issues/new)

We credit everyone whose idea we use. Please only share questions you're allowed to share. To write a problem yourself, see [CONTRIBUTING.md](CONTRIBUTING.md).

Made by [Scott Griffin](https://github.com/scottgriffinm), who is also working on a paid practice app with these problems. This list is free under the [MIT license](LICENSE).
