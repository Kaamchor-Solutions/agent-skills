# Kaamchor agent skills

Ready-made skills for AI assistants and coding agents (Claude Code, Codex CLI, Gemini CLI, OpenCode, Kilo Code, and chat apps that accept a skill file), with one index of every skill Kaamchor publishes.

[![Tests](https://github.com/Kaamchor-Solutions/agent-skills/actions/workflows/tests.yml/badge.svg)](https://github.com/Kaamchor-Solutions/agent-skills/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A skill is a set of written instructions your assistant keeps and follows whenever a certain kind of task comes up. Each skill here is a folder with a `SKILL.md` file, and some carry a helper script or templates. Every skill has a worked example: an invented input and the reply it should produce.

## Every Kaamchor skill

### In this repository

| Skill | What it does | Worked example |
| --- | --- | --- |
| [`notes-to-next-steps`](skills/notes-to-next-steps/SKILL.md) | Turns meeting notes or a transcript into decisions, actions with owners and dates, open questions and contradictions, each traced to the notes. | [Clinic front desk meeting](skills/notes-to-next-steps/examples/clinic-front-desk/) |
| [`clearer-brief`](skills/clearer-brief/SKILL.md) | Turns a vague request into a one-screen brief with labelled assumptions, at most three questions and a review checklist. | [Café monsoon menu](skills/clearer-brief/examples/cafe-monsoon-menu/) |
| [`workflow-untangler`](skills/workflow-untangler/SKILL.md) | Maps one recurring workflow step by step and recommends one small, reversible improvement with a test. | [Hostel electricity shares](skills/workflow-untangler/examples/hostel-electricity-shares/) |
| [`presentation-pair-maker`](skills/presentation-pair-maker/SKILL.md) | Makes a matching PowerPoint deck and interactive HTML companion from one approved brief, and checks the HTML. | [The Riverside Example Hotel](skills/presentation-pair-maker/examples/riverside-example-hotel/) |

The first three are the starter skills offered as gifts on [bekaamchor.com](https://bekaamchor.com/gifts?utm_source=github&utm_medium=readme&utm_campaign=agent-skills). Each one also works pasted into any chat: its "Start here" section explains how.

![The HTML companion from the presentation-pair-maker worked example](docs/media/presentation-pair-maker-example.png)

### Larger skills in their own repositories

| Skill | What it does |
| --- | --- |
| [SPSS Simulator](https://github.com/Kaamchor-Solutions/SPSS-Simulator-Skills) | SPSS-style statistical analysis, with a Python helper that computes the results. Not IBM SPSS. |
| [Power BI-Style Analysis Helper](https://github.com/Kaamchor-Solutions/PowerBI-Simulator-Skills) | Explores spreadsheet data, drafts a data model, DAX and a report layout, with a helper for simple checks. Not Microsoft Power BI. |
| [System Design Coach](https://github.com/Kaamchor-Solutions/System-Design-Coach) | Turns a software idea or a repository into a right-sized PRD and architecture pack, with trade-offs in plain language. |

## Install

### Claude Code: plugin marketplace

```text
/plugin marketplace add Kaamchor-Solutions/agent-skills
/plugin install kaamchor-skills@kaamchor
```

`kaamchor-skills` installs the four skills in this repository. To install one skill, or one of the larger skills, use its own name instead:

```text
/plugin install clearer-brief@kaamchor
/plugin install spss-simulator@kaamchor
/plugin install powerbi-simulator@kaamchor
/plugin install system-design-coach@kaamchor
```

The same works from a shell: `claude plugin marketplace add Kaamchor-Solutions/agent-skills`, then `claude plugin install kaamchor-skills@kaamchor`. Install either the bundle or the single skills, not both, or Claude Code will list each skill twice. Skills from a plugin are named after it, for example `/kaamchor-skills:clearer-brief`.

### Any agent: download a zip

Each [release](https://github.com/Kaamchor-Solutions/agent-skills/releases) has one zip per skill. A zip holds a single folder with only that skill's files: no tests, no CI. Unzip it into your agent's skills folder, or upload it where your assistant accepts a skill zip.

| Harness | Personal folder | Project folder |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/<skill>/` | `.claude/skills/<skill>/` |
| OpenCode | `~/.config/opencode/skills/<skill>/` (also reads `~/.claude/skills/` and `~/.agents/skills/`) | `.opencode/skills/<skill>/` |
| Kilo Code | `~/.kilo/skills/<skill>/` (also reads `~/.agents/skills/`) | `.kilo/skills/<skill>/` |
| Codex CLI | `~/.agents/skills/<skill>/` | `.agents/skills/<skill>/` |
| Gemini CLI | `~/.gemini/skills/<skill>/` or `~/.agents/skills/<skill>/` | `.gemini/skills/<skill>/` |

Example, Claude Code, personal scope:

```sh
unzip clearer-brief.zip -d ~/.claude/skills/
```

Then start the agent and ask for the task in plain words, or call the skill by name (`/clearer-brief` in Claude Code).

### Chat apps without skills

Open the skill's `SKILL.md`, and paste everything from "Instructions for the assistant" to the end into a project's instructions, or at the top of a new chat. The starter skills explain this in their "Start here" section.

## What these skills will not do

Each skill has its own "What this will not do" section. In short:

- They are instructions, not software. They give your assistant no access to your files, apps or accounts.
- They draft; a person decides. No skill sends, books, assigns, pays or publishes anything.
- They do not fill gaps with guesses. Missing owners, dates and facts are labelled as missing.
- The worked examples are invented. No example describes a real person, client or business.

## Build the zips yourself

```sh
python scripts/build_archives.py            # every skill, into dist/
python scripts/build_archives.py clearer-brief
```

The archives are byte-for-byte reproducible from the same commit.

## Tests

```sh
python -m pip install -r tests/requirements.txt
python -m pytest -v
```

The tests check every skill folder: frontmatter `name` equal to the folder, a `description` that says when to use the skill, a "What this will not do" section, a worked example, working relative links, the marketplace listing, the HTML checker against the worked example, and the zips. CI runs them on Python 3.10 to 3.13.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Released under the [MIT License](LICENSE).

## Who builds this

Built by [Kaamchor](https://bekaamchor.com/?utm_source=github&utm_medium=readme&utm_campaign=agent-skills),
a small team that connects the tools a business already uses to AI, with a person keeping the
final say. If this looks like a problem you have,
[book a free 30-minute call](https://bekaamchor.com/contact?utm_source=github&utm_medium=readme&utm_campaign=agent-skills)
or write to [hello@bekaamchor.com](mailto:hello@bekaamchor.com).
More: [demos](https://github.com/Kaamchor-Solutions/demos) ·
[all Kaamchor repos](https://github.com/Kaamchor-Solutions).
