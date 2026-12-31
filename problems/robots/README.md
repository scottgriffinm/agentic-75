# Warehouse Robots

Build · Medium · [All problems](../../README.md#problems)

Inspired by: [Shopify](https://www.hellointerview.com/blog/shopify-ai-enabled-coding)

We’re putting robots into our warehouse. Build the program that drives them. A robot understands three commands, which are F to go forward, L to turn left and R to turn right.

- A robot that can’t go forward stays where it is and continues with its next command.
- When a command is wrong, raise ValueError and don’t move at all.
- Robots start on a free square. Raise ValueError for any other place.

For example:

- a robot in the top left corner faces east and gets FFRF → it goes two squares right and one down

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Warehouse Robots.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Several robots at once</summary>

One robot isn’t enough anymore. Add send_all(commands), which takes commands such as {"Ada": "FF", "Ben": "LF"} and moves all robots at the same time, one step after the other.

- Two robots can never be on the same square or drive through each other.
- When two robots want the same square, both of them wait.
- Robots can drive in a line, one right behind the other.

For example:

- Ada is right behind Ben and both get F → both move

</details>

<details>
<summary>Follow-up 2: Find the way</summary>

Nobody wants to type commands all day. Add path(name, row, column), which returns the commands that bring a robot to a square.

- Use as few commands as possible. A turn takes as long as a step.
- The other robots are parked, and you have to drive around them.
- Return None when there’s no way. The robot doesn’t move yet.

For example:

- a robot facing east wants to go two squares east → FF

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- Four robots stand in a circle and each wants the next one’s square. What does your code do, and is that right?
- What changes when the other robots keep moving while you look for a way?
- Your agent wrote most of this. Which part did you check most carefully, and how?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
