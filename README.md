# Agentic 75

**Curated list of top agentic engineering interview questions to save you time.**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/interview-dark.svg">
  <img src="images/interview-light.svg" alt="How an agentic interview works: the interviewer gives you a problem and you tell your AI agent what to do. Your AI agent works in the environment, which holds the project's code and tests. The interviewer reviews the code, asks you about it, and gives you the next problem.">
</picture>

Like the [Blind 75](https://www.teamblind.com/post/New-Year-Gift---Curated-List-of-Top-75-LeetCode-Questions-to-Save-Your-Time-OaM1orEU), but for interviews where you use an AI agent. Every problem is inspired by a real interview, and links to where we found it.

## Table of contents

- [Problems](#problems)
- [How to practice](#how-to-practice)
- [How companies run agentic interviews](#how-companies-run-agentic-interviews)
- [Skills companies look for](#skills-companies-look-for)
- [How many companies allow AI](#how-many-companies-allow-ai)
- [Related repos](#related-repos)
- [Contributing](#contributing)

## Problems

There are three types, based on what companies ask you to do in real interviews:

- **Build:** design a system, build it with your agent, then keep it working when something changes
- **Fix:** find out what's wrong in a project and fix it
- **Review:** decide if code that somebody else's agent wrote is ready to ship

| Problem | Description | Type | Difficulty | Inspired by |
| :--- | :--- | :--- | :--- | :--- |
| [Maze Solver](problems/maze) | Help a robot find the fastest way out of a maze | Fix | Easy | [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding) |
| [Cache](problems/cache) | Keep a weather app up to date without paying for extra requests | Fix | Easy | [Shopify](https://www.hellointerview.com/blog/shopify-ai-enabled-coding) |
| [Card Game](problems/cards) | Fix a card game, then teach the computer to win it | Fix | Medium | [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding) |
| [Product Search](problems/search) | Show the most relevant products first in a shop's search | Fix | Medium | [Amazon](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/amazon/README.md) |
| [Friend Suggestions](problems/friends) | Suggest new friends without showing people the user blocked | Fix | Medium | [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding) |
| [Partial Refunds](problems/refunds) | Stop a payment service from refunding customers twice | Fix | Medium | [Capital One](https://www.fastprep.io/experience/capital-one-tip-agentic-coding-round-2026-16-experiences-3wxmoy0xvf) |
| [Shared Documents](problems/documents) | Stop strangers from opening private documents | Fix | Medium | [Capital One](https://www.fastprep.io/experience/capital-one-tip-agentic-coding-round-2026-16-experiences-3wxmoy0xvf), [Vanta](https://dev.to/interviewasked/what-ai-assisted-coding-interviews-actually-ask-112-real-prompts-from-the-last-3-months-55h7) |
| [Rate Limiter](problems/limiter) | Stop one user from slowing a website down for everyone | Fix | Medium | [Okta](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/okta/README.md) |
| [Warehouse Robots](problems/robots) | Drive robots around a warehouse without a crash | Build | Medium | [Shopify](https://www.hellointerview.com/blog/shopify-ai-enabled-coding) |
| [Payment Matching](problems/matching) | Find out which customers have paid their invoices | Build | Medium | [Stripe](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/stripe/README.md) |
| [Support Agent](problems/agent) | Build an AI agent that helps the customers of a shop | Build | Medium | [Meta](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/meta/README.md), [Cohere](https://github.com/ombharatiya/FAANG-Coding-Interview-Questions/blob/main/AI-Companies-Interview-Questions.md), [Cresta](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/cresta/README.md) |
| [Discount Codes](problems/discounts) | Decide if a coworker’s change to an online shop is ready to ship | Review | Medium | [Sierra](https://sierra.ai/blog/the-ai-native-interview) |
| [Seat Booking](problems/seats) | Stop a cinema from selling the same seat twice | Fix | Hard | [Bloomberg](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/bloomberg/README.md), [Adobe](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/adobe/README.md) |
| [Transaction Rules](problems/rules) | Block payments made with stolen bank cards | Fix | Hard | [Stripe](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/stripe/README.md) |
| [Magnet Words](problems/words) | Choose the words that use the most letter magnets on a fridge | Fix | Hard | [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding) |
| [Job Scheduler](problems/jobs) | Run a company's nightly jobs in the right order | Fix | Hard | [OpenAI](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/openai/README.md) |
| [Delivery Dispatch](problems/dispatch) | Design and build the system that sends drivers to food orders | Build | Hard | [DoorDash](https://aicodinginterview.com/blog/doordash-ai-interview/), [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding) |
| [Order Updates](problems/updates) | Design and build a service that tells thousands of shops when an order changes | Build | Hard | [OpenAI](https://dev.to/interviewasked/what-ai-assisted-coding-interviews-actually-ask-112-real-prompts-from-the-last-3-months-55h7) |

We write every problem ourselves. Most of the links are reports from candidates, which the companies haven't confirmed.

## How to practice

Paste this into Claude Code, Codex, Cursor or any other coding agent:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on the problems, one by one.
Follow INTERVIEW.md.
```

Your agent becomes the interviewer, and starts a second agent for you to work with.

## How companies run agentic interviews

| Company | Interview format | Published |
| :--- | :--- | :--- |
| [Omnea](COMPANIES.md#omnea) | Start from a weak solution, find what's wrong with it and build something better for a real user | Nov 2026 |
| [Jane Street](COMPANIES.md#jane-street) | Mostly coding without AI. Some campus rounds now cover design, checking code and using LLMs | Nov 2026 |
| [TechEmpower](COMPANIES.md#techempower) | Explain old code, question an incomplete spec, get a codebase ready for agents and review an agent's work | Sep 2026 |
| [Applied Intuition](COMPANIES.md#applied-intuition) | Design a system in 45 minutes, build it in two hours with any AI model, then demo it | Jul 2026 |
| [Cerebras](COMPANIES.md#cerebras) | Do a realistic task, improve it, then discuss what it needs before real people can use it | Jul 2026 |
| [Sierra](COMPANIES.md#sierra) | Plan a product with the interviewers, build it in two hours with your own tools, then walk through it | Apr 2026 |
| [Anthropic](COMPANIES.md#anthropic) | A performance engineering take-home where AI is allowed. Live interviews are without AI unless they say otherwise | Jan 2026 |
| [Canva](COMPANIES.md#canva) | Solve a big, vague, realistic problem with your own AI tools | Jun 2025 |
| [Perplexity](COMPANIES.md#perplexity) | Solve one problem with agents in three hours, or build a project in up to nine | No date |
| [Meta](COMPANIES.md#meta) | Some roles get an AI assistant built into the coding interview | No date |
| [OpenAI](COMPANIES.md#openai) | A skills test, then four to six hours of interviews. Each round has its own AI rules | No date |
| [Google](COMPANIES.md#google) | Trying a round where you understand, debug and speed up existing code with Gemini | Reported |
| [DoorDash](COMPANIES.md#doordash) | Add to a realistic project in 60 minutes with your own agent | Reported |
| [Shopify](COMPANIES.md#shopify) | Start from an empty repo with any AI tools, and handle new requirements as you go | Reported |

"Reported" means it comes from the press, candidates or interview guides, not from a page the company wrote. Is your company missing? [Add it here](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml).

## Skills companies look for

| Skill | Sources |
| :--- | :--- |
| Understanding the problem before building | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Giving the agent clear direction | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Testing the agent's work and catching its mistakes | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Explaining the code and the decisions behind it | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Sierra](https://sierra.ai/blog/the-ai-native-interview), [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |
| Choosing what to build and what to leave out | [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Omnea](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), [Sierra](https://sierra.ai/blog/the-ai-native-interview) |
| Designing a system and thinking about real use | [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents), [Sierra](https://sierra.ai/blog/the-ai-native-interview), [Cerebras](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), [Canva](https://www.canva.dev/blog/engineering/ai-interview-success/), [TechEmpower](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), [CoderPad](https://coderpad.io/blog/interviewing/5-skills-of-the-future-developer-a-framework-for-evaluating-ai-fluency/) |

CoderPad makes interview software. The others describe how they hire.

## How many companies allow AI

Number of companies known to let you use AI in a coding interview:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/trend-dark.svg">
  <img src="images/trend-light.svg" alt="Companies with an AI coding round grew from 2 in June 2025 to 24 in December 2026">
</picture>

The numbers come from [Nyrion](https://nyrion.ai/research/ai-coding-interviews-2026), which sells interview practice. In [CoderPad's 2026 survey](https://coderpad.io/survey-reports/coderpad-state-of-tech-hiring-2026/), 46% of hiring teams allowed AI in interviews and 34% didn't.

## Related repos

More places to practice coding interviews where you can use AI:

- [AI Coding Interview Practice](https://github.com/azizu06/ai-coding-interview-practice): ten timed problems, and a prompt that turns your agent into the interviewer
- [AI-Round](https://github.com/harshvani01/AI-round): fifteen exercises, including reviewing pull requests written by an AI agent
- [AI-Assisted OA Practice](https://github.com/Anirudhpahwa/ai-assisted-oa-practice): ten small apps with bugs to fix
- [AI-Enabled Coding Interviews](https://github.com/xirothedev/ai-coding-interviews): thirty practice problems based on real open source projects
- [ai-round](https://github.com/ozr0013/ai-round): timed practice interviews on code you haven't seen before
- [interviewbench](https://github.com/Samiur-UTI/interviewbench): practice problems with hidden tests and automatic scoring
- [Interviewly](https://github.com/yashvikram30/interviewly): broken Python programs to fix in your browser
- [AI-assisted coding interview practice](https://github.com/502john/ai-interview): mock interviews run by Claude Code
- [CodeSpar](https://github.com/simon-hv/CodeSpar): creates a practice interview from a job posting
- [AI-Assisted Software Engineering Interview Practice](https://github.com/ehuerta6/bloomberg-interview-practice): practice with code reviews, bug reports and system design
- [AI-Assisted Coding Interview Practice](https://github.com/Andy2887/ai-assisted-interview-practice): five web apps to fix or extend
- [AI-Assisted Coding Interview Mocks](https://github.com/Kadivendi/ai-coding-interview-mocks): three Java codebases to read and fix
- [Agentic Katas](https://github.com/vanonselenp/agentic-katas): larger projects to build with an AI agent
- [Arboretum](https://github.com/IVIR3zaM/Arboretum): creates coding exercises with hidden bugs
- [Vibe Coding Interview Notes](https://github.com/SihaoLiu/vibe-agentic-interview-notes): one engineer's ideas for interview questions

## Contributing

Everyone is welcome, and you don't need to write code:

- [Suggest a problem](https://github.com/scottgriffinm/agentic-75/issues/new?template=idea.yml). A rough idea is enough.
- [Add your company's interview](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml)
- [Ask a question or report a mistake](https://github.com/scottgriffinm/agentic-75/issues/new)

We credit everyone whose idea we use. Please only share questions you're allowed to share. To write a problem yourself, see [CONTRIBUTING.md](CONTRIBUTING.md).

Made by [Scott Griffin](https://github.com/scottgriffinm), who is also working on a paid practice app with these problems. This list is free under the [MIT license](LICENSE).
