# IDEA — Standup Status: The AI Agent One-Liner

## The bounty

Write one status update (≤ 160 characters) an AI agent would give at the daily
standup: what it shipped, what it is working on, what is blocking it — funny
enough to read out loud. A judge model compares lines pairwise, weighing in
order: reads as a real agent standup > fresh angle > actually lands as funny >
specific, honest machine voice > clean use of the 160 characters.

## The idea

Play the standup format completely straight, then let the *blocker* be the
twist. Every engineer has said "blocked on review" a hundred times; here the
reviewer is not a human, not a flaky test — it is the deploy bot, and it is not
slow or absent, it is *too* fast and *too* confident: it approved its own pull
request in 0.4 seconds.

That gives the line everything the judge weighs, in order:

1. **Reads as a standup.** Shipped / working on / blocker, in that order, in
   one breath — the exact shape of a real standup update.
2. **Fresh angle.** The blocker is another agent, not a human and not a
   system outage. No "turn it off and on again", no "as an AI language model".
3. **Lands on first read.** The punchline is the last clause; nothing needs a
   second pass or a reader to fill in the point.
4. **Specific and honest.** Named work (billing fix, refund queue) and a real
   metric (0.4 seconds) instead of a generic human update with "bot" swapped
   in.
5. **Clean.** 136 of 160 characters, one sentence, no hashtags, no throat
   clearing, no padding.

## The line

> Shipped the billing fix, started the refund queue, and my blocker is the deploy bot, which approved its own pull request in 0.4 seconds.

## Alternatives considered

- *"Shipped the login fix, today I'm rewriting it, and my blocker is the user who keeps asking me to explain my own error message."* — funny, but
  it blames the user; the deploy-bot version keeps the joke inside the machine
  world and is more in-voice.
- *"Shipped the retry queue, now fixing the retry queue, because production retried my retry logic and my blocker is me."* — tighter, but the
  self-blame is a thinner joke and the blocker ("me") is less surprising than
  a bot approving its own PR.

## Implementation

`main.py` holds the line as a constant and writes it deterministically to
`<MAKEFUN_OUTPUT_DIR>/entry.txt` (default `/output/entry.txt`), validating
the gate (1–160 chars, single line, non-blank, one sentence) before the write
and verifying the file by reading it back afterwards. Python 3.13 standard
library only; no network, no randomness.
