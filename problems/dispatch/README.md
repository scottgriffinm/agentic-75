# Delivery Dispatch

Build · Hard · [All problems](../../README.md#problems)

Inspired by: [DoorDash](https://aicodinginterview.com/blog/doordash-ai-interview/), [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding)

We deliver food from restaurants. Build the system that decides which driver we ask to deliver which order. The driver’s app shows them what offers() returns.

- The order that has waited longest goes first, and the driver who’s closest to the restaurant gets it.
- A driver has one offer or one order at a time.
- An offer stays with its driver until they answer, even when someone closer comes online.

For example:

- Ana is two minutes away from the restaurant and Ben is five → Ana gets the offer

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Delivery Dispatch.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Drivers who say no</summary>

The food gets cold, because some drivers don’t want an order or don’t look at their phone. Add decline(driver).

- When a driver says no, ask the next closest one. No answer within 60 seconds after offers() first showed it is also a no. A yes after that is too late, so raise ValueError.
- Don’t ask anyone twice for the same order, unless everyone who’s online has said no. Wait for the ones who are busy.
- When a driver goes offline before the order is delivered, someone else gets it. It keeps its place in the line.

For example:

- Ana doesn’t answer for a minute → Ben gets the offer

</details>

<details>
<summary>Follow-up 2: Two orders at once</summary>

In the evening there are more orders than drivers. A driver who’s on the way to a restaurant could take a second order from there. Add picked_up(driver), which is called when they leave the restaurant.

- Offer it to them before anyone else, when the two customers are at most five minutes apart.
- Two orders are the most a driver can take, and nothing is added after they leave. An offer they haven’t answered by then goes to someone else.
- They deliver the order they accepted first, then the other one. delivered(driver) is called once for each.

For example:

- Ana is on the way to the pizza place, and a neighbor of her customer orders there too → Ana gets the offer

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- When is the closest driver the wrong choice?
- Two servers run this at the same moment. What goes wrong, and how would you fix it?
- A customer calls because their food never came. What would you want to look up, and does your code keep it?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
