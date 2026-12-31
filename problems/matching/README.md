# Payment Matching

Build · Medium · [All problems](../../README.md#problems)

Inspired by: [Stripe](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/stripe/README.md)

Every month our accountant compares hundreds of invoices with the bank account by hand. Build match(invoices, bank), which does it for them.

- Customers write the invoice number in many ways, such as INV-1001, inv 1001 or Inv.1001.
- When the amount isn’t exactly right, the pair goes under “wrong”. When a customer paid twice, both pairs do.
- When the customer wrote no number at all, match it by the exact amount, up to 14 days after the date of the invoice. Never guess when there’s more than one way to do that.

For example:

- INV-1001 for 1,200.50, and a payment of 1,200.50 with the text “inv1001 thanks” → paid

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Payment Matching.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Paid together</summary>

Some customers pay several invoices at once, and others pay one invoice in several parts.

- One payment can name several invoices. It’s right when the payments and the invoices that belong together add up to the same amount.
- Return one pair for every invoice and payment that belong together.

For example:

- INV-1 for 50.00, INV-2 for 70.00, and one payment of 120.00 for both → both are paid

</details>

<details>
<summary>Follow-up 2: Every morning</summary>

The accountant wants to see it every morning. Add a class Books with add(invoices, bank), which takes what’s new, and report(), which returns the same as match().

- The bank often sends a line again that we already have. It has the same id.
- Money can arrive days later, and sometimes before the invoice.
- The bank can take a payment back. That line has "returns" with the id of the payment, and the invoice counts as unpaid again. Leave both lines out of the report.

For example:

- 20.00 arrives on Monday and 30.00 on Tuesday, for an invoice of 50.00 → wrong on Monday, paid on Tuesday

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- The accountant says a match is wrong. How would you find out what happened?
- When is it better to ask a person than to match a payment automatically?
- What did your agent assume about the bank’s data, and how did you notice?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
