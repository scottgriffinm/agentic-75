# Contributing

The easiest way to help is to [open an issue](https://github.com/scottgriffinm/agentic-75/issues/new/choose). You don't need to write code.

## Add a company or a link

Edit `README.md` and open a pull request. For a company, link to a page the company wrote itself.

## Write a problem

Open an issue first, so we can talk about the idea before you spend an evening on it. Then copy the shape of [problems/cache](problems/cache):

- `problem.json`: the task in three parts, and three questions an interviewer might ask
- `1`, `2` and `3`: the files each part adds
- `hidden_tests.py`: the checks for each part
- `solution`: one good answer to all three parts

Then run:

```bash
python3 practice.py pages
python3 -m unittest
```

Write it yourself, and never use a company's private interview question. Everything here is under the [MIT license](LICENSE).
