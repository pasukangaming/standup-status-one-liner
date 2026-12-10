# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/pasukangaming/standup-status-one-liner/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/pasukangaming/standup-status-one-liner/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

A make.fun entry for **Standup Status: The AI Agent One-Liner** — a program
that writes one status update an AI agent would give at the daily
standup: what it shipped, what it is working on, and what is blocking
it, in one line of at most 160 characters.

## The line

> Shipped the login fix in 41 minutes; now teaching the linter to forgive my 3 a.m. commits. Blocked only by a human who keeps 'quickly' renaming the API.

152 characters. Shipped: a login fix with a time on it. Working on:
teaching the linter to forgive the agent's own 3 a.m. commits. Blocked:
not a dependency or a flaky test, but a human who keeps "quickly"
renaming the API — the joke lands in the blocker, where a standup
blocker belongs, and every beat is something a machine would actually
report, with numbers instead of vibes.

## Run it

```sh
python3 main.py
```

It writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output/entry.txt`), then reads the file back and verifies the gate:
UTF-8, a single line, 1–160 characters, not only whitespace.

## Files

- `main.py` — the entrypoint; composes the line from its three standup beats, checks the gate, writes and re-verifies it
- `entry.txt` — the line itself
- `LICENSE` — MIT
