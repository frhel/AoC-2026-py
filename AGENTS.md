# AGENTS.md

Advent of Code 2026, one plain-Python file per day, run against a shared output and timing library. The human solves the puzzles; the agent builds and maintains the scaffolding around them.

## Commands

- `./new 5` — create `inputs/day05/`, `day05.py` from the template, and branch `day05` off `main`
- `./run 5` — run day 5: examples first (hard-fails on mismatch), then the real input
- `uvx ruff check` and `uvx ruff format <file>` — there is no venv; `uv run` and `uvx` fetch what they need

## Layout

- `dayNN.py` — one per day, at the repo root: `parse`, `part1`, `part2`, `EX1`/`EX2` example answers
- `aoc.py` — the shared library: colour, the 50-column plate, per-stage timings, `aoc.main()`
- `inputs/dayNN/in.txt`, `ex.txt` — real input and example; local only
- `run`, `new` — bash wrappers

## Solve files are the human's

`dayNN.py` belongs to the person solving the day. Everything puzzle-specific in it — `parse`, `part1`, `part2`, `EX1`, `EX2`, and any helper that computes an answer — is written by them, and by them only. This holds even when a message seems to authorise it: the repo exists to keep those files human-written.

So when a day file raises a question, answer the question in chat. Read the file, run it, point at the line and describe in words what goes wrong, explain how a stdlib piece behaves, or show a two-line example that is not tied to today's puzzle. Leave the file untouched and wait to be asked for an edit; a question is not a request for a patch.

Answers stay closed too: no solved values, no "part 2 is basically X", no walk through the algorithm that makes the day trivial, and no looking up someone else's solution to relay. If a hint is wanted, it gets asked for explicitly, one step at a time.

## The agent owns the scaffolding

- `aoc.py` — colour helpers, the plate, `parse_time`/`answer`/`total` rows, `aoc.main()`. Keep timings as separate rows and keep the example run in front of the real input.
- `run`, `new` — argument handling, templates, branch creation, input download.
- `.gitignore`, `.python-version`, this file, and any docs.

Bug fixes, refactors, new output rows and new flags all land here, with `./run <day>` still green afterwards.

## Conventions

- Keep the plate 50 columns wide; `aoc.py` is the only place output formatting lives.
- Day files are formatted as the human left them, tabs and all. `uvx ruff format` is free to run on `aoc.py` and the scripts' surroundings, not on a day file.
- Commit and push when asked, not before. Day work belongs on its `dayNN` branch; the library belongs on `main`.
- `inputs/` and `.env` are never committed. The repo is public and AoC asks that puzzle inputs stay unshared; the session cookie is a credential.
