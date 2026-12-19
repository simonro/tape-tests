# Tape Test: the 9 / 20 EMA pullback, 18,541 trades

The receipt for the Tape to Edge video. Everything the video says comes from the files in this folder.

**Verdict: FAIL.** The rule set lost in both periods after costs, and was about zero before costs.

| | Nov 2022 to Dec 2025 | Jan to Jul 2026 |
|---|---|---|
| Trades | 15,725 | 2,816 |
| Winners | 23.0% | 23.9% |
| Average trade, after costs | -0.09R | -0.11R |
| Average trade, before costs | -0.01R | -0.03R |

## What was tested

A 5 minute 9 / 20 EMA pullback on 21 large, liquid US stocks and ETFs. The idea comes from a public video by
TraderTV Live ("The ONLY 2 Moving Averages You Need for Day Trading!"). That video does not give every rule as a
number, so the stop, the exit, the definition of chop, the hours and the trade cap are my own choices. This is a
test of my version of the setup. It is not a test of that channel or of a trader who reads chop by eye.

## Files

- `rules.md`: every rule, frozen before the first run, and who decided it.
- `params.yaml`: every threshold, declared before the first run. Nothing was tuned afterwards.
- `strategy.py`: the strategy logic. It runs on my private backtest harness (NautilusTrader), so read it as the
  exact definition of the rules, not as a one-click program.
- `report.html`: the full report. Download it and open it in a browser.
- `trades.csv`: all 18,541 trades with entry, exit, stop and R.
- `summary.json`: the headline numbers.

## Method and limits

- One run. No parameter search, no second attempt.
- Alpaca SIP one minute bars. Signals on closed 5 minute bars only.
- $250 risk a trade, $0 commission, one cent of slippage on every fill.
- Big liquid names only. Small "stocks in play" were not tested.
- One cent a fill is an assumption. Your fills may be better or worse.

Education only, not financial advice. A historical backtest is not a promise about the future.
