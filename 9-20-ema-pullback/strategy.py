"""9 / 20 EMA pullback and reclaim with a VWAP + opening-range trend filter (rules.md). Simon's idea, 2026-12-18."""
from __future__ import annotations

import math

from btlab.base import LONG, SHORT, IntradayConfig, IntradayStrategy, SignalBar
from btlab.config import TICK
from btlab.indicators import EMA, SessionVWAP

OPEN_MIN = 9 * 60 + 30


class Config(IntradayConfig, frozen=True):
    ema_fast: int = 9
    ema_slow: int = 20
    warmup_bars: int = 60  # 5m bars since the last indicator reset before any decision
    or_minutes: int = 30
    stop_ticks: int = 1
    allow_long: bool = True


class Strategy(IntradayStrategy):
    def __init__(self, config: Config):
        super().__init__(config)
        self.fast = EMA(config.ema_fast)
        self.slow = EMA(config.ema_slow)
        self.vwap = SessionVWAP()
        self.or_high = -math.inf
        self.or_low = math.inf
        self.pull_low: float | None = None  # lowest low since the long touch bar (rule 6)
        self.pull_high: float | None = None  # mirror for shorts

    def on_session_start(self, session: str, split_day: bool) -> None:
        self.vwap.reset()
        self.or_high, self.or_low = -math.inf, math.inf
        self.pull_low = self.pull_high = None
        if split_day:
            self.fast.reset()
            self.slow.reset()

    def on_signal_bar(self, bar: SignalBar) -> None:
        c = self.config
        if bar.tf == 1:  # rules 2 and 3: session VWAP and the opening range from 1m bars
            self.vwap.update(bar.high, bar.low, bar.close, bar.volume)
            if bar.ts.hour * 60 + bar.ts.minute <= OPEN_MIN + c.or_minutes:
                self.or_high = max(self.or_high, bar.high)
                self.or_low = min(self.or_low, bar.low)
            return
        f, s = self.fast.update(bar.close), self.slow.update(bar.close)
        if bar.warmup or self.slow.count < c.warmup_bars:
            return

        if self.in_position or self.pending_entry:
            self.pull_low = self.pull_high = None  # a fill consumes the pullback; a fresh touch is needed
            side = self.position_side
            if (side == LONG and bar.close < s) or (side == SHORT and bar.close > s):
                self.exit_now("ema20_close")  # rule 10
            return

        # rules 6 and 7: track the pullback on each side
        if bar.close < s:
            self.pull_low = None
        elif self.pull_low is not None or bar.low <= f:
            self.pull_low = bar.low if self.pull_low is None else min(self.pull_low, bar.low)
        if bar.close > s:
            self.pull_high = None
        elif self.pull_high is not None or bar.high >= f:
            self.pull_high = bar.high if self.pull_high is None else max(self.pull_high, bar.high)

        # rule 8: the reclaim bar is the first close beyond the 9 EMA; it consumes the pullback either way
        mins = bar.ts.hour * 60 + bar.ts.minute
        in_window = self._window(mins, bar.session)
        vw = self.vwap.value
        if self.pull_low is not None and bar.close > f:
            low, self.pull_low = self.pull_low, None
            if in_window and c.allow_long:
                if f > s and min(f, s) > vw and min(f, s) > self.or_high:  # rule 4
                    self.enter(LONG, low - c.stop_ticks * TICK, None, bar, "reclaim")
                else:
                    self.note(bar, LONG, "chop_filter")
        if self.pull_high is not None and bar.close < f:
            high, self.pull_high = self.pull_high, None
            if in_window and c.allow_short:
                if f < s and max(f, s) < vw and max(f, s) < self.or_low:
                    self.enter(SHORT, high + c.stop_ticks * TICK, None, bar, "reclaim")
                else:
                    self.note(bar, SHORT, "chop_filter")

    def _window(self, mins: int, session: str) -> bool:
        h, m = self.config.entry_start.split(":")
        return int(h) * 60 + int(m) <= mins <= self._entry_end(session)
