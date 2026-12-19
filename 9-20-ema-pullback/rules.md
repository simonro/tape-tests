# Our idea: 9 / 20 EMA pullback and reclaim, VWAP + opening range filter

Status: frozen 2026-12-18 with Simon's decisions below. Thresholds in params.yaml were declared before any run.
This is Simon's own rule set. It is not a test of the TraderTV Live video (that one stopped at triage).

## Rules

| # | Rule | Who | Mechanical? |
|---|---|---|---|
| 1 | 5-minute bars built from 1m, regular hours, closed bars only. 9 EMA and 20 EMA of 5m closes | TraderTV video | yes |
| 2 | Session VWAP from (high+low+close)/3 weighted by volume on 1m bars, fresh every day | lab convention | yes |
| 3 | Opening range = high and low of 09:30 to 10:00 | Simon D1 (30 minutes, from Base Hits) | yes |
| 4 | Trend filter, long: 9 EMA above 20 EMA, and both EMAs above VWAP and above the opening range high, read at the close of the entry bar. Short: 9 below 20, both below VWAP and below the opening range low | Simon D1 | yes |
| 5 | Anything else is chop: no trade | Simon D1 | yes |
| 6 | Pullback (long): a 5m bar whose low is at or below the 9 EMA. The pullback low is the lowest low from that bar on | Simon D2 | yes |
| 7 | A 5m close below the 20 EMA cancels the pullback; a new touch is needed | Simon D2 | yes |
| 8 | Reclaim bar: the first 5m bar, the touch bar or later, that closes above the 9 EMA. Entry at market on that close if rule 4 is true and the time is inside rule 12. If not, no trade, and the pullback is used up: a new touch is needed | Simon D2; TraderTV "close back over that nine" | yes |
| 9 | Stop: one tick below the pullback low, fixed once placed | Simon D3 | yes |
| 10 | Exit: first 5m close below the 20 EMA (market), or the stop, or the flat time | Simon D4 | yes |
| 11 | Shorts mirror rules 6 to 10 | Simon D6 | yes |
| 12 | Entries on 5m closes from 10:05 to 14:00; flat by 15:55 | Simon D7 (the 10:00 bar completes the range) | yes |
| 13 | At most 2 filled entries per symbol per day, one position per symbol | Simon D8 | yes |
| 14 | Universe: the 21 cached names, 2022-11-01 to 2026-07-31; holdout from 2026-08-01 sealed | Simon D5 | yes |

## Simon's decisions (2026-12-18)

- D1 trend filter: VWAP + 30-minute opening range (no tuned threshold).
- D2 pullback: low touches the 9 EMA or deeper, no 5m close below the 20; entry on the first close back above the 9.
- D3 stop: pullback low.
- D4 exit: trail, exit on a 5m close below the 20 EMA.
- D5 universe: 21 cached names. D6: longs and shorts. D7: entries 10:00 to 14:00. D8: max 2 trades per symbol per day.

## Not decided by Simon (harness defaults)

Fixed $250 risk per trade, $0 commission plus 1 adverse tick per fill, flat 15:55 (earlier on half days),
$100,000 notional cap and 1% volume participation cap per position, no cap on open positions across the basket (21),
so no setup is skipped because another symbol is in a trade.

## How each rule is coded

- EMAs run continuously across sessions on regular-hours 5m closes (standard chart behavior with extended hours off),
  seeded with warm-up bars; no trade until 60 5m bars exist for the symbol.
- "At or below the 9 EMA" compares the bar's low with the 9 EMA value at that bar's close.
- The touch bar may also be the entry bar (low at or below the 9, close above it). This is the literal reading of D2.
- After an exit, a fresh touch bar is required before the next entry (the old pullback is consumed on fill).
- Entry fill: the next 1m bar's open plus one adverse tick (harness market order). R is measured from that fill to the stop.
- A reclaim bar that fails the filter (logged as `chop_filter`) or falls outside the entry window consumes the pullback, so an old pullback low can never become the stop of a much later entry (clarified 2026-12-18 before any run).
- The 5m bar ending 15:55 and later are not seen (flat time), so the EMAs skip the last minutes of each day.
- On a split ex-date the EMAs restart and need 60 bars again.
- The filter is read only on the entry bar. It is not an exit: a trade stays on if VWAP or the range is lost, until rule 10.
- Earlier period 2022-11-01 to 2025-12-31, later period 2026-01-01 to 2026-07-31 (config.OOS_START).

## Known gaps

- A pullback that only tags the 9 EMA can leave a stop a few cents from the entry. Such trades are size-capped by
  notional and are the most cost-sensitive; the report shows results at 2x slippage.
- The same-bar touch and reclaim (see above) makes entries frequent in a tight trend. It is declared, not tuned.
- 21 correlated large caps and index funds: on a trend day many fire together. Day-block bootstrap is M2.
- One declared rule set, one run. No sweep. Any change after seeing results is a new strategy folder and a new trial.
