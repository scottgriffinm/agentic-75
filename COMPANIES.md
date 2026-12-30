# How companies run agentic interviews

Every interview here is written down step by step, with a link to where it came from. Where a company hasn't said something, we say so instead of guessing.

[Back to Agentic 75](README.md)

## What they have in common

Most of these interviews ask you to do the same four things:

1. **Understand the problem.** It's vague on purpose. Ask who it's for, what matters most and what you can leave out. Applied Intuition has you design the system out loud before you build anything.
2. **Build it with AI.** Where companies give a length, it's usually one to three hours. Interviewers look at how you direct the AI, and whether you check what it gives you.
3. **Go further.** Omnea adds new requirements while you work. Cerebras asks what you'd improve, and what would have to change before real people could use it.
4. **Explain it.** You show what you built and defend your decisions.

Many companies still keep at least one round without AI, so practice that too.

## From the companies themselves

### Omnea

**Source:** [How we redesigned our technical coding interview for the AI era](https://www.omnea.co/blog/how-we-redesigned-our-technical-coding-interview-for-the-ai-era), Nov 2026

1. You get a weak solution to start from. Say what's wrong with the code and with the product.
2. Build something better for a real user. You decide what to build.
3. The interviewer adds product requirements while you work.

**AI:** Expected. You can't finish well without it.

**What they look for:** product sense, directing AI to good and tested code, and how you communicate and prioritize.

**Not public:** the length, and the other rounds.

### Jane Street

**Source:** [Our software engineering interviews are changing (a little)](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/), Nov 2026

1. Most rounds are the same as before: you and an interviewer or two write a program together and talk as you go.
2. They're trying new rounds with some campus candidates, on software design, checking the quality of code, and using LLMs to write it.
3. Experienced candidates get a wider mix, including system design and past work.

**AI:** Only in some of the new rounds. They tell you what to expect when you come in.

**What they look for:** good instincts for building software, and clear thinking about what your tools are good and bad at.

**Not public:** the details of the new rounds. They're still changing them.

### TechEmpower

**Source:** [Hiring in the age of agentic AI](https://www.techempower.com/blog/2026/09/11/hiring-in-the-age-of-agentic-ai/), Sep 2026

1. Talk in depth about complex work you've done.
2. Read some confusing old code and explain what it does.
3. Build something simple from an incomplete spec. The skill is asking the right questions first.
4. Get a codebase ready for AI agents. Then explain how you'd do a task with AI, and how you'd review the code an agent wrote for it.
5. Senior candidates also get a system design interview.

**AI:** Part of step 4.

**What they look for:** careful reading, good questions, and noticing when code that looks right is wrong.

**Not public:** how long each step takes.

### Applied Intuition

**Source:** [Hiring engineers for the age of agents](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents), Jul 2026

1. A 45-minute coding screen.
2. A 45-minute system design interview, usually about a problem they've really had.
3. Two hours to build a working prototype of the system you just designed.
4. A demo to a panel of engineers: what you built, what you decided and what you'd do differently.

**AI:** Not in the first screen. In the build, any model and any framework.

**What they look for:** practical skill, handling something unfamiliar, technical communication and logical thinking. The screen without AI covers clean code.

### Cerebras

**Source:** [Hiring engineers for an AI-native world](https://www.cerebras.ai/blog/hiring-engineers-for-an-ai-native-world), Jul 2026

1. Start with a clear task, such as adding something to an existing service, exploring a small repo or looking into a set of data.
2. Then it opens up: what would you improve, and which assumptions would you question?
3. Talk about what would have to change before it could run for real: reliability, security, monitoring and scale.
4. There are also system design and behavioral interviews.

**AI:** Expected in some rounds. They tell you in advance which ones.

**What they look for:** checking the AI's work is one of their strongest signals, along with framing the problem and making good tradeoffs. They expect more of senior candidates here.

**Not public:** the length and the order of the rounds.

### Sierra

**Source:** [The AI-native interview](https://sierra.ai/blog/the-ai-native-interview), Apr 2026

1. A system design interview, which replaced their coding phone screen.
2. **Plan:** choose a product to build, in a field you know. The interviewers ask questions to make the idea stronger.
3. **Build:** they leave you alone for two hours. You can change or cut your plan as you go.
4. **Review:** demo it, then go through the code, your decisions, how you used AI and what it would take to run it for real.
5. They were also trying out a debugging interview: review and improve a coworker's unfinished pull request in a medium-sized codebase.

**AI:** Any tools you like in the build.

**What they look for:** initiative, judgment, product thinking and understanding systems. They send you the criteria in advance.

### Anthropic

**Source:** [Designing AI resistant technical evaluations](https://www.anthropic.com/engineering/AI-resistant-technical-evaluations), Jan 2026, and [candidate AI guidance](https://www.anthropic.com/candidate-ai-guidance)

1. For performance engineers, a take-home of programming puzzles. You solve each one in as few instructions as possible, with a very limited set of instructions.
2. This is the third version. They replaced the earlier ones because new Claude models did as well as strong candidates.

**AI:** Allowed in that take-home. Not in live interviews or other take-homes, unless they tell you otherwise.

**Not public:** the other rounds. This describes one team's take-home.

### Canva

**Source:** [Yes, you can use AI in our interviews](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/), Jun 2025, and [an interviewer's guide](https://www.canva.dev/blog/engineering/ai-interview-success/), Oct 2025

This is for backend, frontend and machine learning engineers.

1. You get a big, vague, realistic problem. Their example is a system that controls takeoffs and landings at a busy airport.
2. Ask questions and sketch your approach before you build.
3. Build it with your own tools, at a quality you'd send to a coworker for review.
4. Explain every decision, what you'd improve and how it would scale.

**AI:** Expected. Bring the tools you normally use.

**What they look for:** problem solving, owning the code, and using AI while staying in control. Showing off AI tools, rushing through features and leaving everything to the AI all count against you.

**Not public:** the length, and the other rounds.

### Perplexity

**Source:** [Technical interviewing portal](https://interviewresources.perplexity.ai/), read Dec 2026

Each role gets a different mix of these:

1. **[Agentic coding](https://interviewresources.perplexity.ai/agentic-coding/):** solve one technical problem with agents, in three hours at home or 60 to 120 minutes live.
2. **[Spike round](https://interviewresources.perplexity.ai/spike-round/instructions/):** send three project ideas, then get up to nine hours to build a project inspired by them. It ends with a 10 to 20 minute recap.
3. **[Hands-on coding](https://interviewresources.perplexity.ai/hands-on-coding/):** 30 to 60 minutes live, in several parts.
4. A practical assessment, a system design interview, or an interview where you solve problems in your main area of expertise.
5. Usually at least one round that isn't technical.

**AI:** Agentic coding requires agents, and the spike round allows any AI tool. Hands-on coding and the practical assessment don't allow AI or outside help. The only exceptions are reading language documentation and asking a search or AI tool how a library works.

**What they look for:** how much works, how you solve problems, and using AI without adding bugs or needless complexity.

### Meta

**Source:** [Hiring process](https://www.metacareers.com/hiring-process/), read Dec 2026

1. A call with a recruiter. Some roles may start with a form.
2. Interviews by phone or video, with coding or a case study.
3. Some roles get an AI assistant built into the coding tool, and it's there in design interviews too.

**AI:** Expected in the rounds that have it. You can choose between Claude, ChatGPT, Gemini and Meta's models, and can't use your own tools.

**What they look for:** problem solving, coding, debugging and collaboration.

**Not public:** the task. [A guide from Coditioning](https://www.coditioning.com/blog/13/meta-ai-enabled-coding-interview-guide) describes an hour on one small codebase, in stages.

### OpenAI

**Source:** [Interview guide](https://openai.com/interview-guide/), read Dec 2026

1. A call with a recruiter or hiring manager.
2. One or more skills tests: pair coding, a take-home project or a technical test.
3. Final interviews: four to six hours with four to six people, over one or two days.

**AI:** Different in each round. They tell you what's allowed.

**What they look for:** well-designed solutions, good code that runs fast, good tests, and how you reason and work with others.

## Reported by others

These come from the press, candidates or interview guides, not from a page the company wrote.

### Google

**Source:** [Entrepreneur](https://www.entrepreneur.com/business-news/google-is-testing-a-new-rule-transform-job-interviews), May 2026. A Google spokesperson confirmed the test.

1. A code comprehension round: understand existing code, find the bugs and make it faster.
2. For people early in their career, one technical interview becomes a talk about open-ended engineering problems.
3. The "Googleyness and Leadership" round adds a design conversation about your past work.

**AI:** Gemini, in the code comprehension round. It's a test with some US teams, for early and mid-career roles.

**What they look for:** how you prompt, check the output and debug.

### DoorDash

**Source:** [aicodinginterview.com](https://aicodinginterview.com/blog/doordash-ai-interview/), Nov 2026, which summarizes DoorDash's own post

1. Get a guide in advance, and set up your own computer.
2. Spend 60 minutes adding to a small, realistic project while you share your screen, such as a system that sends drivers to orders.

**AI:** Required in this round, and agents are allowed. Not allowed in other live rounds unless the interviewer invites it.

**What they look for:** finding your way around the code, checking the AI's work, debugging, and choosing what to do first. You don't have to finish everything.

### Shopify

**Source:** [Hello Interview](https://www.hellointerview.com/blog/shopify-ai-enabled-coding), read Dec 2026, based on reports from candidates and interviewers

1. A call with a recruiter.
2. An AI coding interview. You start with an empty repo, and the problem grows as you go.
3. A full set of interviews, with a second AI coding round.

**AI:** Any tools you like.

**What they look for:** you make the design decisions, test as you go and clean up what the AI wrote.

## Add your company

Do you interview engineers? [Tell us how it works](https://github.com/scottgriffinm/agentic-75/issues/new?template=company.yml), or edit this page and open a pull request. Please only share what's public.
