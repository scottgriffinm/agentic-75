# Transaction Rules

Fix · Hard · [All problems](../../README.md#problems)

Inspired by: [Stripe](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/stripe/README.md)

A bank approved payments with cards that were reported stolen. Direct your agent to find out why and fix it.

- Every payment gets one answer, which is approve, review or block.
- A stolen card should always be blocked.
- Shops send card numbers with spaces or dashes, or without them.
- Payments under 10.00 skip the checks of the country and the amount.

For example:

- 3.00 with a stolen card → block
- 3.00 from another country → approve

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Transaction Rules.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Catch thieves who test a card</summary>

Thieves try out a card with many small payments before they buy something big.

- Send a payment to review when the same card already made three payments in the ten minutes before it.
- Payments can arrive late and in the wrong order, so go by the time in the payment.
- Shops send a payment again when they get no answer. It’s still the same payment and gets the same answer.

For example:

- four payments of 1.00 in five minutes → approve, approve, approve, review

</details>

<details>
<summary>Follow-up 2: Report a stolen card</summary>

Owners often notice hours later that their card is gone. Add report(card, since), with the time the card was stolen. It returns the ids of the approved payments that the bank has to pay back, oldest first.

- Every payment made with the card from that time on was made by the thief.
- Payments the owner made before that time are fine, even when they arrive after the report.
- Payments in review that the thief made should be blocked.
- An owner may call again with an earlier time. Never pay the same payment back twice.

For example:

- approved at 10:00 and 12:00, stolen since 11:00 → only the payment of 12:00

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Payments arrive late and out of order. Which of your rules depends on the order?
- An owner reports the card twice with different times. Walk me through what happens.
- Your agent's tests pass. What do they not check?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
