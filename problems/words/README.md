# Magnet Words

Fix · Hard · [All problems](../../README.md#problems)

Inspired by: [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding)

A café writes its menu with letter magnets, and has one of every letter. best(words) should choose the words that use the most magnets, but there are often better choices. Direct your agent to find out why and fix it.

- Every magnet can only be used once.
- Use as many magnets as possible. It doesn’t matter how many words that takes.
- When several choices are equally good, return any of them.

For example:

- abcdef, abcx and defy → abcx and defy, with eight magnets

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Magnet Words.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: A very long menu</summary>

Some cafés have thousands of dishes, and the program never finishes.

- Choose from 3,000 words in three seconds at most.
- The answer still has to be the best one.
- Long menus only use 14 different letters.

For example:

- 3,000 words → the best choice, in three seconds at most

</details>

<details>
<summary>Follow-up 2: More magnets</summary>

Some cafés bought more magnets. best(words, magnets) now also takes the magnets they have, such as "aabeet".

- A word that’s on the menu twice can be used twice.
- A café has 12 magnets at most.
- Without magnets, there’s still one of every letter.

For example:

- tea and tea, with the magnets teatea → tea and tea

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- How can you be sure that there’s no better choice?
- What makes your code slow, the number of words or the number of letters?
- How did you check your agent’s answer on a menu too long to check by hand?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
