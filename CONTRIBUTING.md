# Contributing

Tape Tests holds the receipts for Tape to Edge videos that test a trading idea. Each folder is one test and is
frozen once its video is out, so the files always match what the video said.

## What helps

- **Found a mistake?** Open an issue with the file, the line and what you expected. If a number in a README or
  a video disagrees with `trades.csv`, that is a bug and I want to know.
- **Want a strategy tested?** Open a "Test request" issue. Link the source and quote the rules it states.
  A source that gives every entry, stop and exit as a number can be tested as written. One that does not gets
  my own choices for the gaps, and the receipt says which rules are mine.

## What will not be merged

- Changes to a published test's rules, parameters, trades or report. A new rule set is a new test in a new folder.
- Tuned parameters chosen after seeing the results.
- Anything presented as a signal, a recommendation or a promise of returns.

## Checks

`python tools/verify.py` recomputes each test's headline numbers from its `trades.csv` and compares them with
`summary.json`. CI runs it on every push. It needs Python 3.10 or newer and nothing else.

Security reports go through private vulnerability reporting, see `SECURITY.md`.
