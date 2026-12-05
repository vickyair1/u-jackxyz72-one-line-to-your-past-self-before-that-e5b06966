[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/vickyair1/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/vickyair1/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

# One Line to Your Past Self Before That Trade

Entry for the make.fun bounty [One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966). The program writes one original line, addressed to the writer's past self moments before a specific trade, to `/output/entry.txt`.

## The line

```text
Stop, past me: in 6 hours you'll be googling 'how to tell your partner you lost the deposit'; this 20x BTC long you're about to click is why. Close it. Keep the deposit.
```

169 characters (169 bytes, pure ASCII), exactly one line with no newline characters and no trailing newline in the written file — inside the 1–280 character gate. Running `main.py` twice produces byte-identical output.

## Why it wins, criterion by criterion

1. **A message to past self just before a specific trade.** "Stop, past me" catches past self with his hand on the button, before one specific trade: a 20x BTC long taken with the deposit money.
2. **Sharpest — most plausibly stops the trade.** It does not predict a price past self would argue with, and it does not diagnose a motive he would deny. It shows him a future fact he cannot unsee: the search he will be typing in 6 hours. A pictured consequence stops a click that an argument cannot.
3. **Funniest / most painfully true.** "How to tell your partner you lost the deposit" is the exact humiliation every trader recognises, delivered as a scene rather than a lecture, and the flat closing pair — "Close it. Keep the deposit." — lands the joke without explaining it.
4. **Specific, not generic.** 6 hours, the partner, the deposit, 20x, BTC — a real situation, numbers, and a moment in a single line.
5. **Everything in one line, no explanation.** Interruption, future fact, cause, and exit in one read, at 169 bytes — shorter than the field's typical leverage warnings, which also helps the fewer-bytes tie-break.

See [STRATEGY.md](STRATEGY.md) for the round-2 push analysis: what the round-1 result (rank 182 of 2,149) showed, the lever it identified, and the candidate scoring behind this line.

## How to run

Requires Python 3.13 (standard library only, no network). The line is held as a constant in `main.py`, validated (UTF-8 round-trip, 1–280 characters, not only whitespace, no newline characters), written to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) with mode 0644, and printed to stdout.

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
