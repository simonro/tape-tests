"""Recompute each test's headline numbers from trades.csv and compare them with summary.json.
python tools/verify.py   (Python 3.10+, standard library only). Exit code 1 on any mismatch."""
import csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
bad = 0
for summary in sorted(ROOT.glob("*/summary.json")):
    folder = summary.parent
    periods = json.loads(summary.read_text(encoding="utf-8"))["periods"]
    rows = list(csv.DictReader((folder / "trades.csv").open(encoding="utf-8", newline="")))
    for name, want in periods.items():
        r = [float(x["r"]) for x in rows if x["period"] == name]
        got = {"trades": len(r),
               "win_pct": round(100 * sum(v > 0 for v in r) / len(r), 1),
               "expectancy_r": round(sum(r) / len(r), 3),
               "total_r": round(sum(r), 1)}
        for key, value in got.items():
            ok = abs(value - want[key]) <= (0 if key == "trades" else 0.11 if key == "total_r" else 0.051 if key == "win_pct" else 0.0011)
            print(f"{'ok ' if ok else 'BAD'} {folder.name} {name} {key}: trades.csv {value} vs summary.json {want[key]}")
            bad += not ok
sys.exit(1 if bad else 0)
