# Card Game

Fix · Medium · [All problems](../../README.md#problems)

Inspired by: [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding)

In our card game you take three cards that add up to 18, until the table is empty. Players say the game sometimes ends while they can still take cards. Direct your agent to find out why and fix it.

- Any three cards on the table that add up to 18 can be taken, even when some have the same number.
- Every card can only be used once.
- When someone tries to take the wrong cards, raise ValueError and leave the game as it is.

For example:

- the cards 4, 7 and 7 are on the table → they can be taken

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Card Game.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Play against the computer</summary>

People want to watch the computer play. choose(game) in the new file player.py picks its moves, and it loses most games.

- Win more than half of the games.
- The computer can remember the cards that were taken, but it can’t look into the deck. When it knows the same, it always makes the same move, so people can check that it’s fair.
- It has to be quick, so 300 whole games can take three seconds at most.

For example:

- 300 games → more than 150 wins

</details>

<details>
<summary>Follow-up 2: A new game every day</summary>

Every day, all players get the same cards and compare how they did. Add daily(day) to game.py, which returns the 33 cards for a day.

- There’s always at least one way to win.
- Everyone gets the same cards on the same day, on every phone.
- It shouldn’t be easier to win than a normal game because of the way the cards are laid out.

For example:

- daily("2027-01-31") → 33 cards that can all be taken

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- How do you know your player is better, and not just lucky?
- Why does your player pick the cards it picks? When does that go wrong?
- How would you find out how good the best possible player is?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
