# Product Search

Fix · Medium · [All problems](../../README.md#problems)

Inspired by: [Amazon](https://github.com/kevin-2023-code/Tech-Interview-Questions/blob/main/companies/amazon/README.md)

People who search the shop for shoes see socks first. Direct your agent to find out why and fix it.

- Only show products that have every word of the search in their name or description.
- Products with more of the words in their name come first. Equally good products stay in the order of the catalog.
- Match whole words, so a search for car doesn’t show a carpet.

For example:

- shoes → Running shoes, then Socks to wear with shoes
- red shoes → only products with both words

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Product Search.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Forgive typing mistakes</summary>

One search in ten finds nothing because of a typing mistake.

- A word may have one letter wrong, missing or extra.
- Words with fewer than four letters still have to match exactly.
- Products that match exactly always come before products that match only with a mistake.

For example:

- sheos → nothing, because two letters are wrong
- shoos → Running shoes

</details>

<details>
<summary>Follow-up 2: Sold out and sponsored products</summary>

Products can now have "sold_out": True, and brands can pay for "sponsored": True to be shown first.

- Sold out products come after all other products.
- Show the best sponsored product at the very top. All others stay in their normal place.
- People stop trusting a shop that puts the wrong thing on top. Only do it for a product that has every word in its name without a typing mistake, and that people can buy.

For example:

- shoes, with sponsored Trail shoes → Trail shoes, then everything else as before

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Two rules disagree about which product comes first. How did you decide?
- What gets slow when the shop has a million products?
- How would you find out whether forgiving typing mistakes made search worse?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
