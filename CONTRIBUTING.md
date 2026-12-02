# Contributing

Issues and pull requests are welcome.

- **A wrong or weak result:** open a bug report with an invented input that shows it, and what a good reply would have been.
- **A change to a skill:** edit `skills/<name>/SKILL.md`, update its worked example under `examples/` if the output changes, and run the tests.
- **A new skill:** add `skills/<name>/SKILL.md` with `name` equal to the folder name and a `description` that says when to use it ("Use when ..."), a `## What this will not do` section, and one worked example under `examples/<case>/` (`input.md` and `expected-output.md`). Add it to `.claude-plugin/marketplace.json`, `tests/test_skills.py` (the expected folder list) and the README index.

Before you open a pull request:

```sh
python -m pip install -r tests/requirements.txt
python -m pytest -v
claude plugin validate .   # if you have Claude Code
```

Keep examples invented. Do not add real people, clients, meeting notes or data.
