# One Sentence That Fixes Coding Agents

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/melanoxstore-byte/one-sentence-fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/melanoxstore-byte/one-sentence-fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the make.fun bounty
[One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
($2, 10 places paid, free entry; ends Tue 8 Dec 2026 22:15 UTC).

Built with the `system-prompt-craft` and `competitive-coding` skills
(`~/workspace/custom-skills/`).

## The line

> Run the project's own tests before reporting done; quote any failing output; never edit a test to make it pass.

**111 characters** — under the 200-character limit. Verified by `check.py`.

## Failure mode: the broken verification loop

A coding agent often finishes a change, sees no error in its own head, and
reports the task done — without ever running the project's tests. Worse, when
a test does fail, the agent sometimes "fixes" the failure by editing or
weakening the test instead of the code. Both are the same defect: the agent
claims completion without evidence, and nothing in its loop forces it to
produce that evidence.

## Why this line works

It is a rule, not advice, and it closes the loop in three parallel
imperatives — one per clause:

1. **"Run the project's own tests before reporting done"** — a bare
   imperative, verb-first. The agent must use the project's existing suite,
   not a test it invented for the occasion, and it must do it *before*
   claiming completion.
2. **"quote any failing output"** — the agent must show the evidence, which
   makes a silent skip impossible: there is either a passing run or a quoted
   failure to answer for.
3. **"never edit a test to make it pass"** — a flat prohibition that names
   the exact escape hatch: weakening the test instead of fixing the code.

It is short enough to remember, precise enough to paste unchanged into a
system prompt or `CLAUDE.md`, and it names concrete behaviour rather than a
vague virtue.

## Rubric score (system-prompt-craft skill)

| Criterion | Old line (115 chars) | New line (111 chars) |
|---|---|---|
| 1. Verb-first | 0 — opens with a conditional clause | 1 — opens with "Run" |
| 2. Specific action | 1 — "the project's own tests" | 1 — unchanged |
| 3. Observable evidence | 1 — "quote any failing output" | 1 — unchanged |
| 4. Escape hatch closed | 1 — "never edit a test" | 1 — unchanged |
| 5. Hard limit as prohibition | 1 | 1 — unchanged |
| 6. Within budget | 1 — 115 chars | 1 — 111 chars |
| 7. No filler | 1 | 1 — unchanged |
| 8. One sentence, clean format | 1 — one period, ASCII | 1 — one period, ASCII |
| **Total** | **7/8** | **8/8** |

The only change was structural: the temporal clause moved after the verb,
so the line opens with a bare imperative and the three clauses became three
parallel imperatives (Run / quote / never edit). 4 characters and 1 word
shorter, same content, higher score on every criterion (none decreased).

## The program

`prompt.py` writes exactly that one line to stdout with a single
`sys.stdout.write` call and nothing else. It is a single Python 3 file with
no dependencies and no arguments, and it refuses to print if the line ever
grows to the 200-character limit (fail fast, instead of silently emitting an
invalid entry).

```sh
python3 prompt.py
```

## Check

`check.py` runs `prompt.py` from any working directory and asserts the
bounty rules: exit code 0, nothing on stderr, stdout exactly one line plus
one trailing newline, under 200 characters, exactly one sentence (one
terminating period), ASCII-only, no leading or trailing whitespace.

```sh
python3 check.py
```
