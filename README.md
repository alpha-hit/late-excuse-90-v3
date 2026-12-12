# Late Excuse 90 — Final Round

Funniest One-Line Excuse for Being Late — a deterministic one-line entry
(make.fun bounty).

[![make.fun · u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/alpha-hit/late-excuse-90-v3/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/alpha-hit/late-excuse-90-v3/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

## The entry (final round)

> "Sorry I'm late: my toddler hid my keys in the toilet, flushed twice, then demanded three fruit snacks and a piggyback as ransom."

23 words, 128 characters. Round 1 (snooze) ranked 2609 of 2970 and round 2
(GPS versus geese) climbed to 1669 of 4271, so the final takes a fresh
angle: a toddler hostage negotiation, settled in fruit snacks.

## How it works

`main.py` assembles the line from its story beats (crime, escalation,
ransom), then gates it — one line, exactly 23 words and 128 characters,
beats in order, punchline last, and none of the burned angles (GPS, geese,
snooze, alarm, train, traffic). It prints the line and writes exactly one
file, `entry.txt`, into `$MAKEFUN_OUTPUT_DIR` (mode 0644), reading it back
to verify byte-for-byte.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT
