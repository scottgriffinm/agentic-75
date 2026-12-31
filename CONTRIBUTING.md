# Contributing

The easiest way to help is to [open an issue](https://github.com/scottgriffinm/agentic-75/issues/new/choose). You don't need to write code.

## Add a company

Edit [COMPANIES.md](COMPANIES.md) and add a row to the table in `README.md`. Write down the steps in order, the rules about AI and what the company looks for, and link to where it says so. If something isn't public, say that.

## Write a problem

Open an issue first, so we can talk about the idea before you spend an evening on it. Then pick a type and copy the shape of the example:

- **Build:** like [Order Updates](problems/updates). Start from almost nothing, and leave the design open. The tests should only check what a user would notice.
- **Fix:** like [Cache](problems/cache). Start from a small project where something is wrong.
- **Review:** like [Discount Codes](problems/discounts). Start from a change that looks finished and passes its own tests, but isn't ready. `change.diff` shows the change.

A good problem has something an agent is likely to miss, and a person can find by thinking about who uses it. Every problem has:

- `problem.json`: the task, one or two follow-ups, three questions an interviewer might ask, and links to the interviews that inspired it
- `1`: the starting code. `2` and `3`: files the follow-ups add, if any
- `hidden_tests.py`: the checks for the task and each follow-up
- `solution`: one good answer to all of it

Then run:

```bash
python3 practice.py pages
python3 -m unittest
```

Write it yourself, and never use a company's private interview question. Everything here is under the [MIT license](LICENSE).
