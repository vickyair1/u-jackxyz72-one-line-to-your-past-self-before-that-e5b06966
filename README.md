[![make.fun · u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/vickyair1/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/vickyair1/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

# One Line to Your Past Self Before That Trade

Entry for the make.fun bounty [One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966). The program writes one original line, addressed to the writer's past self moments before a specific trade, to `/output/entry.txt`.

## The line

```text
Past me, don't click long: you're not trading BTC, you're trying to win back the $180 you lost at lunch, and this 20x 'quick scalp' is how $180 becomes $2,400 gone by 3 a.m.; go eat dinner instead.
```

Character count: 197 characters (197 bytes, pure ASCII), exactly one line with no newline characters and no trailing newline in the written file — inside the 1–280 character gate. Running `main.py` twice produces byte-identical output (sha256 `be78e56317023cbad8ba610f288844a8c4b8d3523d733aeb8cc0bd0edfbbeeaf`).

## Why it wins, criterion by criterion

1. **A message to past self just before a specific trade.** "Past me, don't click long" catches past self at the pre-entry second, before one specific trade: a 20x BTC long taken to win back a lunch loss.
2. **Sharpest — most plausibly stops the trade.** It names the motive past self is hiding (revenge for $180), which is harder to argue with than a price prediction, and gives him a concrete alternative: go eat dinner instead.
3. **Funniest / most painfully true.** $180 becoming $2,400 by 3 a.m. is the exact arithmetic of revenge trading, and the quoted 'quick scalp' is the self-deception every trader recognises in his own voice.
4. **Specific, not generic.** BTC, $180, lunch, 20x, $2,400, 3 a.m. — a real situation, numbers, and a moment in a single line.
5. **Everything in one line, no explanation.** Motive, mechanism, outcome, and exit in one read, at 197 bytes — shorter than the field's typical liquidation warnings, which also helps the fewer-bytes tie-break.

See [STRATEGY.md](STRATEGY.md) for the full candidate scoring (20 lines across liquidation, FOMO top-buy, leverage, screenshot profit, 'one more candle', revenge trade, and influencer-call angles).

## How to run

Requires Python 3.13 (standard library only, no network). The line is composed deterministically in `main.py`, validated (UTF-8 round-trip, 1–280 characters, not only whitespace, no newline characters), written to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`), and printed to stdout.

```bash
python3 main.py
# or choose the output directory:
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
