# Shared Documents

Fix · Medium · [All problems](../../README.md#problems)

Inspired by: [Capital One](https://www.fastprep.io/experience/capital-one-tip-agentic-coding-round-2026-16-experiences-3wxmoy0xvf), [Vanta](https://dev.to/interviewasked/what-ai-assisted-coding-interviews-actually-ask-112-real-prompts-from-the-last-3-months-55h7)

A customer changed the number in the address of our website, and read a document from another company. Direct your agent to find out how and fix it.

- Only the owner can open a private document. Team documents are for everyone who is in that team right now.
- Whoever can open a document can also edit it and comment on it.
- People shouldn’t be able to find out that a document they can’t open exists.

For example:

- Cem opens Ana’s private document → NotFound, the same as for a document that doesn’t exist

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Shared Documents.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Share a document</summary>

People want to share documents with someone from another team. Add share(person, id, other, how), where how is "view" or "edit", and stop_sharing(person, id, other).

- Only the owner can share a document or stop sharing it.
- People who can view a document can comment on it, but not edit it.
- Raise NotAllowed, a new error, when someone can see a document but can’t do what they tried.

For example:

- Ana lets Cem view her document, and Cem edits it → NotAllowed

</details>

<details>
<summary>Follow-up 2: Share a folder</summary>

Some people share a hundred documents one by one. Add create_folder(person, title, inside=None), which returns a number, move(person, id, folder) and share_folder(person, folder, other, how).

- Sharing a folder shares everything in it, also the folders inside it and what’s added later.
- When someone can view a document but edit its folder, or the other way around, they can edit.
- Only the owner of a document can move it, and only into their own folders. Moving it to None takes it out.

For example:

- Ana shares a folder with Cem, and later puts a document into it → Cem can open the document

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Someone adds a new function to this file next month. What stops them from making the same mistake?
- Which ways to leak a document did your agent miss, and how did you find them?
- We have ten million documents. Which part of your code gets slow first?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
