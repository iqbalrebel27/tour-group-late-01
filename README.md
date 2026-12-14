# The Funniest One-Line Excuse for Being Late

[![make.fun · u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/iqbalrebel27/tour-group-late-01/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/iqbalrebel27/tour-group-late-01/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

A tiny program that writes one one-line excuse for being late to
`entry.txt`: an apology opening, one specific sidewalk scene (stuck
behind a slow tour group on your own street), and a deadpan turn in the
final clause — you arrive late, but educated about where you live. No
traffic, alarm, cat, GPS or machine-voice cliches; the joke lands on
the speaker, so it stays warm. The text is validated in code against
the bounty gate (UTF-8, 1-140 characters, one line) before it is
written.

## Run

```sh
python3 main.py
cat output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write `entry.txt` somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
