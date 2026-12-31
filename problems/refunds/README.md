# Partial Refunds

Fix · Medium · [All problems](../../README.md#problems)

Inspired by: [Capital One](https://www.fastprep.io/experience/capital-one-tip-agentic-coding-round-2026-16-experiences-3wxmoy0xvf)

Some customers were refunded twice for the same payment. Direct your agent to find out why and fix it.

- A shop sends its request again when it doesn’t get an answer.
- A repeated request should get the same answer as the first one.
- Any other request to refund that payment again should be rejected.

For example:

- refund payment 7 → refunded 40.00
- the same request again → refunded 40.00

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Partial Refunds.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Refund part of a payment</summary>

Merchants want to refund part of a payment.

- A request can include an amount in cents. Without one, refund whatever is left.
- The total refunded can’t be more than the original payment.

For example:

- refund 15.00 of payment 7 → refunded 15.00

</details>

<details>
<summary>Follow-up 2: Send refunds through the bank</summary>

Refunds now have to be sent through the bank, using send() in the new file bank.py.

- The bank sometimes declines a refund or doesn’t answer in time. Raise RefundError when that happens.
- Customers should never be sent more than they paid.

For example:

- refund 15.00, but the bank declines → RefundError

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- The bank doesn't answer. Has the customer been paid or not, and what do you do next?
- What makes two requests the same request?
- Where could your code still send a customer more than they paid?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
