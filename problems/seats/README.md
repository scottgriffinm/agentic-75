# Seat Booking

Fix · Hard · [All problems](../../README.md#problems)

Inspired by: [Bloomberg](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/bloomberg/README.md), [Adobe](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/adobe/README.md)

A cinema sold the same seat to two people. Direct your agent to find out why and fix it.

- The website runs on several servers, and many people book the same show at the same moment.
- People who book different seats should all get them.
- Friends want to sit together, so give a customer all the seats they asked for or none.

For example:

- Ana and Ben both book A1 → one gets A1, the other gets BookingError
- Ana books A1 while Ben books A2 → both get their seats

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Seat Booking.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Hold seats</summary>

People lose their seats while they look for their card. Add hold(request), which takes the same request as book().

- A hold keeps the seats for one customer for ten minutes. Then anyone can have them.
- The customer turns the hold into a booking with book().
- Some people try to keep a whole row, so a customer can hold six seats at most.

For example:

- Ana holds A1, then Ben books A1 → BookingError for Ben
- Ben books A1 eleven minutes later → Ben gets A1

</details>

<details>
<summary>Follow-up 2: Take payment</summary>

book() now has to take 12.00 for each seat, using charge() in the new file payments.py.

- A payment can take longer than ten minutes, be declined or get no answer. Raise BookingError when it fails.
- People press Book again when nothing seems to happen.
- Nobody should pay for a seat they don’t get, and no seat should be empty on the night because of a failed payment.

For example:

- Ana books A1, but her card is declined → BookingError, and A1 is free

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Two people press Book in the same millisecond. Show me the line that stops the second one.
- A payment succeeds, but the hold ran out while it was going through. What does the customer see?
- Which of these cases did you ask your agent to test, and which did you test yourself?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
