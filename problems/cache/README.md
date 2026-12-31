# Cache

Fix · Easy · [All problems](../../README.md#problems)

Inspired by: [Shopify](https://www.hellointerview.com/blog/shopify-ai-enabled-coding)

The weather app sometimes shows yesterday’s forecast. Direct your agent to find out why and fix it.

- The weather service makes a new forecast every hour.
- Every request to the weather service costs money.
- People type the same city in different ways.

For example:

- Paris, two hours after the last look → a new forecast
- Paris, ten minutes later → the saved forecast

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Cache.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Save fewer cities</summary>

The app runs out of memory because it saves every city anyone looks up.

- Save 100 cities at most.
- Keep the cities people come back to.
- A search engine looks up thousands of towns every night.

For example:

- a new city when 100 are saved → its forecast, and one saved city is dropped

</details>

<details>
<summary>Follow-up 2: Work when the service is down</summary>

The weather service sometimes doesn’t answer, and fetch() in weather.py raises Unavailable.

- People would rather see an old forecast than none, as long as they can tell. Add "old": True to it.
- Yesterday’s forecast is still worse than none.
- The app freezes for ten seconds every time the service doesn’t answer.

For example:

- Paris, two hours later, but the service is down → the saved forecast with "old": True

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Two people look up the same city at the same moment. How many requests go out?
- How did you check that a forecast really expires, without waiting an hour?
- Your agent says part 3 is done. What would you try yourself before you believe it?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
