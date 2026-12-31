# Maze Solver

Fix · Easy · [All problems](../../README.md#problems)

Inspired by: [Meta](https://www.hellointerview.com/blog/meta-ai-enabled-coding)

A robot gets out of every maze, but it often takes the long way. Direct your agent to find out why and fix it.

- The robot starts at S, gets out at E and can’t drive through #.
- Always take the way with the fewest moves.
- Some mazes are as big as a warehouse, with 100 rows and 100 columns.

For example:

- E is three squares to the right of S → RRR
- a wall all around S → None

## Practice

Paste this into your coding agent, and it will interview you on this problem:

```text
Clone https://github.com/scottgriffinm/agentic-75
and interview me on Maze Solver.
Follow INTERVIEW.md.
```

## Follow-ups

<details>
<summary>Follow-up 1: Drive around the mud</summary>

Some squares are now muddy, and they are marked with ~ in the maze.

- Driving onto a muddy square takes five seconds. Every other move takes one second.
- Always take the quickest way, even when it has more moves.

For example:

- one muddy square ahead, or three dry moves around it → the three dry moves

</details>

<details>
<summary>Follow-up 2: Watch the battery</summary>

The robot now stops when its battery is empty. Add a second argument, so that solve(maze, battery) gets the number of seconds a full battery lasts.

- The robot starts with a full battery, and every second of driving uses one second of it.
- Driving onto a square marked + fills the battery again and takes one second like any dry square.
- The robot may arrive at E or + with an empty battery.
- Without a second argument, the battery never runs out.

For example:

- E is five moves away, a charger is two moves away, and the battery lasts four → a way past the charger

</details>

<details>
<summary>Questions an interviewer might ask</summary>

- How do you know the way it finds is the quickest, and not just a quick one?
- Why is remembering which squares you've visited not enough once there's a battery?
- What would you ask your agent for, to make sure it handles a warehouse?

</details>

## Files

[Code you start from](1) · [Hidden tests](hidden_tests.py) · [Solution](solution)

Found a mistake in this problem, or have an idea to improve it? [Let us know](https://github.com/scottgriffinm/agentic-75/issues/new/choose).
