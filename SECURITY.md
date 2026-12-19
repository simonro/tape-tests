# Security Policy

Tape Tests is a set of published backtest receipts: rules, strategy code, reports and trade lists. Nothing here
runs as a service, connects to a broker or asks for credentials.

## Reporting a problem

If you find something that should not be public (a key, a personal detail, a file that is not a backtest
output), please **do not open a public issue**. Use GitHub's **private vulnerability reporting** from the
Security tab of this repository.

A wrong number or a mistake in the rules is not a security issue. Open a normal issue for that, it is welcome.

## What is in this repository

- No API keys, account numbers or real trades. Every trade listed is a simulated fill from a historical backtest.
- No market data files. Results are derived from Alpaca SIP bars, which are not redistributed here.
