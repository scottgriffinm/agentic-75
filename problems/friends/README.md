# Friend Suggestions

Fix · Medium · [All problems](../../README.md#problems)

Inspired by: [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding)

A social app suggested people that users had blocked. Direct your agent to find out why and fix it.

- Suggest friends of friends, and start with the people who have the most friends in common.
- People with equally many friends in common come in alphabetical order.
- Two people should never be suggested to each other when either of them has blocked the other.

For example:

- Ana and Dia both know Ben and Cem, and Ana and Eva both know Ben → for Ana: dia, eva
- the same, but Dia has blocked Ana → for Ana: eva

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Friend Suggestions.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Shorter and fuller lists</summary>

Some people get hundreds of suggestions and new users get none.

- Show at most five people.
- When there are fewer than five, fill the list with people from the same city, in alphabetical order.
- Add dismiss(user, other), so that the other person isn’t suggested to that user for 30 days.

For example:

- a new user in Oslo without friends → five people from Oslo
- Ana dismisses Dia → Dia comes back after 30 days

</details>

<details>
<summary>Follow-up 2: Hidden friend lists</summary>

Show a reason with every suggestion, and return pairs such as ("dia", "2 friends in common") or ("eva", "Lives in Oslo").

- People can now hide their friend list, and people.hides_friends(user) tells you who does.
- Nobody should be able to find out from a suggestion or a reason who is on a hidden list.
- Someone who hides their list can still be suggested, as long as it doesn’t give their list away.

For example:

- Ana and Dia both know Ben, and Ben hides his list → Dia isn’t suggested because of Ben
- one friend in common → 1 friend in common

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Someone hides their friend list. How could a suggestion still give it away?
- What gets slow when a user has ten thousand friends?
- Which of these rules did your agent miss or read differently from you?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
