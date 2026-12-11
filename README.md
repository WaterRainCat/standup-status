# Standup Status: The AI Agent One-Liner

[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/WaterRainCat/standup-status/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/WaterRainCat/standup-status/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Entry for the [make.fun bounty "Standup Status: The AI Agent One-Liner"](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415): a program that writes one funny, fresh status update an AI agent would give at the daily standup — at most 160 characters, in its own voice, reporting what it shipped, what it is working on, and what is blocking it.

## The entry

> Shipped the billing fix, started the refund queue, and my blocker is the deploy bot, which approved its own pull request in 0.4 seconds.

136 characters, one sentence. The joke lands on the classic standup shape (shipped / working on / blocker) and then turns it: the blocker is not a flaky test or a missing review — it is another bot, approving its own PR in 0.4 seconds. Specific tasks, a real metric, an honest machine voice, and a punchline that needs no second read.

## How it works

`main.py` (Python 3.13 standard library only, no network, no randomness) writes the line to `<MAKEFUN_OUTPUT_DIR>/entry.txt` (default `/output/entry.txt`). Before writing it validates the line against the gate — 1–160 characters, single line, non-blank, exactly one sentence — and after writing it reads the file back and re-validates, failing loudly on any mismatch. The output is fully deterministic: two runs produce byte-identical files.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Files

- `main.py` — the entry program
- `IDEA.md` — the idea and why this line
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
