# Discount Codes

Review · Medium · [All problems](../../README.md#problems)

Inspired by: [Sierra](https://sierra.ai/blog/the-ai-native-interview)

Your coworker Sam used an agent to add discount codes to our online shop, and wants to ship them today. Review the change and tell your interviewer what you’d say to Sam. Then get it ready to ship.

- The change is already in the code. change.diff shows what Sam’s agent changed.
- A code takes a percentage or an amount off. It works through its last day, and once for each customer.
- Customers who don’t use a code shouldn’t notice any difference.
- Sam says all the tests pass, and they do.

For example:

- Ana buys a shirt for 24.00 with SPRING20 → she pays 19.20

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Discount Codes.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Returns</summary>

Sam’s agent also wrote returns.py, so customers can send things back. Review it the same way, then get it ready to ship.

- Customers get back what they paid for the things they return.
- They can return things one at a time. Once everything is back, they have all their money back.

For example:

- Ana buys two mugs with SPRING20 for 20.00 and returns one → she gets 10.00 back

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Which problem would have cost the shop the most money, and how did you find it?
- All of Sam’s tests passed. What did they miss, and is any of them wrong?
- Sam’s agent will write the next change too. What would you do so these mistakes don’t come back?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
