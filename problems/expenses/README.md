# Split Expenses

Fix · Easy · [All problems](../../README.md#problems)

Friends share the costs of a trip, but at the end the app says they owe the wrong amounts. Direct your agent to find out why and fix it.

- All balances together should always add up to zero.
- When an amount can’t be split evenly, the people listed first pay one cent more.
- The person who pays doesn’t always take part.

For example:

- Ana pays 10.00 for Ana, Ben and Cem → ana 6.66, ben -3.33, cem -3.33
- Ana pays 10.00 for Ben → ana 10.00, ben -10.00

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Split Expenses.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Settle up</summary>

Nobody knows who should pay whom. Add settle(expenses), which returns the payments that bring every balance to zero, such as ("ben", "ana", 333).

- Nobody should have to pay someone and also be paid by someone.
- There should always be fewer payments than people.
- People who owe nothing shouldn’t appear.

For example:

- Ben owes 5.00 and Ana gets 5.00 → ben pays ana 5.00

</details>

<details>
<summary>Follow-up 2: Pay in other currencies</summary>

The next trip crosses a border. An expense in another currency has a "rate", such as "1.0837", which turns its amount into euros.

- Balances and payments are always in euro cents.
- Turn the whole expense into euros first. Round it to the nearest cent, and round half a cent up.
- When a hotel gives money back, the expense has a negative amount.

For example:

- 100.00 at a rate of "1.0837" → 108.37 euros
- the hotel gives Ana 6.00 back for Ana and Ben → ana -3.00, ben 3.00

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Why count in cents and not in euros with decimals?
- Is your list of payments the shortest one possible? How do you know?
- Which check would catch a mistake your agent made with a refund?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
