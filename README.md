# One sentence that makes a stranger smile

[![make.fun · u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![rank](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/fmx951066688-rgb/makefun-stranger-smile/rank.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)
[![reward](https://make.fun/badge/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083/fmx951066688-rgb/makefun-stranger-smile/reward.svg)](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083)

Entry for the [make.fun bounty "One sentence that makes a stranger smile"](https://make.fun/bounty/u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

- **Prize pool:** $2 USDC — 1st place $1, 2nd place $0.60, 3rd place $0.40
- **Deadline:** 2026-12-08 21:20 CST (13:20 UTC)
- **Task:** write one sentence (max 280 characters) that would make a complete stranger smile — funny, warm, or clever; one sentence only, no links, no wallet addresses. Judged on warmth and wit.

## The sentence

> Somewhere out there, a stranger is having a better day just because someone like you exists in the world — and today, that stranger is me.

**138 characters** — one sentence, no links, no wallet addresses.

## Why this sentence

The warmth comes first: it tells the reader their mere existence already
improved someone's day, no achievement required. The wit is in the turn at
the end — "that stranger is me" — which folds the speaker into the sentence
and makes the compliment feel personal rather than generic. It is addressed
to a complete stranger, yet it lands like something said face to face.

## How it works

`main.py` (Python standard library only, no network) writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), as exact UTF-8 bytes with no trailing newline and file mode `0644`, then prints the sentence and its character count.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
