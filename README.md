# Tape Tests

[![CI](https://github.com/simonro/tape-tests/actions/workflows/ci.yml/badge.svg)](https://github.com/simonro/tape-tests/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

The receipts for the Tape to Edge videos that test a trading idea. A video makes a claim, I write the rules as
code, run them on real historical prices, and put everything here: the rules, the strategy code, the full report
and every trade.

- **Every number in a video comes from a file in this repository.** You can recount it yourself.
- **One run per test.** Rules and parameters are frozen before the first run and never tuned afterwards.
- **Costs are included.** Every fill pays slippage, and each receipt says how much.
- **I test the strategy, not the person.** When a source leaves a rule open, the receipt says which choices are mine.
- **Free, MIT licensed, no signup.** Nothing is sold here.

Not financial advice. A historical backtest is not a promise about the future.

## Tests

| Test | Trades | Period | Verdict | Receipt |
|---|---|---|---|---|
| 9 / 20 EMA pullback, 5 minute, 21 large US stocks and ETFs | 18,541 | Nov 2022 to Jul 2026 | FAIL | [9-20-ema-pullback](9-20-ema-pullback/) |

## How to read a receipt

Each folder holds the same files:

- `README.md`: what was tested, the headline table and the limits.
- `rules.md`: every rule, and who decided it (the source or me).
- `params.yaml`: every threshold, declared before the first run.
- `strategy.py`: the strategy logic. It runs on my private backtest harness (NautilusTrader), so read it as the
  exact definition of the rules, not as a one-click program.
- `report.html`: the full report. Download it and open it in a browser.
- `trades.csv`: every trade with entry, exit, stop and R.
- `summary.json`: the headline numbers.

R is the result of a trade divided by what it risked. A trade that loses its full stop is -1R.

## Check the numbers

```
python tools/verify.py
```

It recomputes trade counts, win rates and average R from each `trades.csv` and compares them with
`summary.json`. Python 3.10 or newer, no packages to install.

## Privacy and your data

This repository is files only. Nothing runs in the background, nothing connects to a broker and nothing is
collected. Every trade listed is a simulated fill from a historical backtest, not a real order. Market data
(Alpaca SIP bars) is not redistributed here.

## Contributing

Found a wrong number, or want a strategy tested? See [CONTRIBUTING.md](CONTRIBUTING.md).

## Who made this

Simon, a day trader. I show the numbers and build my own tools.

- YouTube: [@tapetoedge](https://www.youtube.com/@tapetoedge)
- X: [@tapetoedge](https://x.com/tapetoedge)

## License

MIT, see [LICENSE](LICENSE).
