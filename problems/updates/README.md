# Order Updates

Build · Hard · [All problems](../../README.md#problems)

Inspired by: [OpenAI](https://dev.to/interviewasked/what-ai-assisted-coding-interviews-actually-ask-112-real-prompts-from-the-last-3-months-55h7)

We deliver parcels for thousands of online shops. Build the service that tells each shop when one of its orders changes. Our website calls accept(update), and our machines call work() again and again to send the updates.

- A customer is waiting while accept() runs, so it can’t wait for a shop.
- Shops go down. Keep trying for a day, then give up. A shop that comes back should have its updates within an hour.
- A machine can be switched off at any moment, and no update should be lost.
- database.py is an empty database and shops.py is a stand-in for the shops. The rest of the design is up to you.

For example:

- The shop “bikes” is down for two hours → it gets its updates less than an hour after it’s back

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Order Updates.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: One shop goes down</summary>

Our biggest shop went down on a busy day, and every other shop got its updates hours late.

- A shop that’s down takes 30 seconds to fail. Other shops should still get their updates within a minute.
- The same is true when one shop suddenly has thousands of updates.
- Try a shop that’s down at most once a minute, so it has a chance to recover.

For example:

- “bikes” is down with 200 updates waiting, and “books” gets a new update → “books” has it within a minute

</details>

<details>
<summary>Follow-up 2: More machines</summary>

One machine can’t keep up anymore, so several now call work() at the same moment. Shops also say that some orders went from “delivered” back to “shipped”.

- Updates for the same order have to arrive in the order we accepted them.
- Two machines should never be sending the same update.
- When a machine is switched off while it’s sending, another one takes over within ten minutes.

For example:

- “shipped” and then “delivered” are accepted, and two machines start working → the shop gets “shipped” first

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Can a shop ever get the same update twice? Show me where in the code, and what you’d tell the shops.
- We grow from thousands of updates a day to thousands a second. What breaks first, and what would you change?
- It’s three in the morning and a shop says its updates stopped. How would you find out why?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
