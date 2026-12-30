# Agentic 75

**Curated list of top agentic engineering interview questions to save your time.**

## What is this?

Like the [Blind 75](https://www.teamblind.com/post/New-Year-Gift---Curated-List-of-Top-75-LeetCode-Questions-to-Save-Your-Time-OaM1orEU), but for interviews where you use an AI agent. It's free. The first 10 are here, and [your suggestions](#contributing) will fill the rest.

- [Question list](#question-list)
- [How to practice](#how-to-practice)
- [What interviewers look for](#what-interviewers-look-for)
- [Interview formats by company](#interview-formats-by-company)
- [Trends](#trends)
- [Related](#related)
- [Contributing](#contributing)
- [FAQ](#faq)

## Who is this for?

- Software engineers with an interview coming up that allows AI
- Interviewers who need better questions

## Question list

| Problem | Description | Difficulty |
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

Every question has three parts: fix a bug, add a feature, then handle a harder requirement.

## How to practice

You need Python 3, a Mac or Linux, and any coding agent.

```bash
git clone https://github.com/scottgriffinm/agentic-75
cd agentic-75
python3 practice.py start cache
```

1. Open your agent in the new folder and read `TASK.md`.
2. Solve part 1 with your agent.
3. Run `python3 practice.py check cache`. If the hidden tests pass, you get the next part.
4. After part 3, answer the interviewer's questions out loud without your agent.

A strong agent can pass many of these on its own. In an interview you also have to explain the code and catch the agent's mistakes, so practice that too.

## What interviewers look for

- Ask about unclear requirements before you start
- Break the work into small steps
- Test the agent's code, including edge cases
- Notice when the agent is wrong
- Explain every line you submit

## Interview formats by company

From the companies' own posts. Formats change, so check with your recruiter.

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

## Trends

Companies with a coding round that allows AI, by the date each was first reported ([Nyrion](https://nyrion.ai/research/ai-coding-interviews-2026), which sells interview practice):

```mermaid
%%{init: {"xyChart": {"width": 700, "height": 260}, "themeVariables": {"xyChart": {"plotColorPalette": "#2f6feb"}}}}%%
xychart-beta
    x-axis ["Jun 2025", "Sep 2025", "Dec 2025", "Mar 2026", "Jun 2026", "Sep 2026", "Dec 2026"]
    y-axis "Companies" 0 --> 25
    bar [2, 4, 8, 13, 18, 23, 24]
```

- Jul 2025: [Meta tells employees some candidates can use AI](https://www.404media.co/meta-is-going-to-let-job-candidates-use-ai-during-coding-tests/) (404 Media)
- 2026: [Google confirms it will test interviews with Gemini](https://finance.yahoo.com/sectors/technology/articles/asking-kid-math-test-without-151500986.html) (Yahoo Finance, citing Business Insider)
- 2026: [46% of hiring teams allow AI in interviews, 34% don't, 20% decide case by case](https://coderpad.io/survey-reports/coderpad-state-of-tech-hiring-2026/) (CoderPad)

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

No code needed:

- [Suggest a question](https://github.com/scottgriffinm/agentic-75/issues/new?template=idea.yml). A rough idea or a link is enough.
- [Add a company's interview format](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml)
- [Report a problem](https://github.com/scottgriffinm/agentic-75/issues/new)

To write a question yourself, see [CONTRIBUTING.md](CONTRIBUTING.md). You'll be credited. Please don't share a company's private questions.

## FAQ

**Are these real interview questions?** No. They're original questions based on how companies describe their interviews.

**Won't the next AI models be trained on these?** Probably. It's still good practice for you, and we'll update the questions regularly.

**Can I use these to interview people?** Yes, but change them first, because the solutions are public. You can have an agent plant a new bug:

> Add one realistic bug to this code, the kind a good engineer could miss in review. Don't add comments or hints. Then write a test that fails because of it and passes without it, and show the test only to me.

Check the bug yourself before you use it.

**Who made this?** [Scott Griffin](https://github.com/scottgriffinm). I couldn't find a good list, so I started one. I'm also making a paid practice app that uses these questions. This list will stay free.

## License

[MIT](LICENSE)
