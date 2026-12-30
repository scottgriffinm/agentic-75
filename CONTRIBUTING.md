# Contributing

The easiest way to help is to [open an issue](https://github.com/scottgriffinm/agentic-75/issues/new/choose). You don't need to write code.

## Add a company or a link

Edit `README.md` and open a pull request. For a company, link to a page the company wrote itself.

## Write a problem

Open an issue first, so we can talk about the idea before you spend an evening on it. Then copy the shape of [problems/cache](problems/cache):

- `problem.json`: the task, two follow-ups, and three questions an interviewer might ask
- `1`: the starting code. `2` and `3`: files the follow-ups add, if any
- `hidden_tests.py`: the checks for the task and each follow-up
- `solution`: one good answer to all of it

Then run:

```bash
python3 practice.py pages
python3 -m unittest
```

Write it yourself, and never use a company's private interview question. Everything here is under the [MIT license](LICENSE).
