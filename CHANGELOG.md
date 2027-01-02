# Changelog

All notable changes to Chief of staff are listed here. Versions follow semantic versioning.

## v0.5.2

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `fits.py --busy` took negative hours and more than 16 hours a day, and could crash. It now stops with a message.
- Fixed: `fits.py` read `1h60` as two hours. Minutes after the hours now run from 0 to 59; anything else is named under NOT READ.
- Fixed: `fits.py --weekend` dropped a day it could not read without a word. It now stops and names it. `--weekend none` means no days off.
- Fixed: an item with no date that only annoys vanished from the output. It now gets a NO DATE line.
- New: `--me founder,Asha` counts rows with those names in `who` as your own work.
- New: an optional `waits` column. A MOVE line then says who to ask for the new date.

## v0.5.1

- The page has a new title: "Chief of Staff: sort what matters today from what can wait". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.5.0

- New: `fits.py` adds up the work due by each date, compares it with your free hours, names the first day it breaks and the cheapest item to move, then gives at most three things for today, a plan by day and a stop list.
- New: `references/fit-the-week.md`, with the scale for what breaks and three messages: a new date, a no and a task given away.
- The path for one person comes first. Everything for a team of agents moved word for word into `references/running-a-team.md`. `SKILL.md` is shorter and gives a result before it asks questions.
- The worked example is one week that looked fine and did not fit. The team example is kept as `worked-example-team.md`.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `chief-of-staff-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.
