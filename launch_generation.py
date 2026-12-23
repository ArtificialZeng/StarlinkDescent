"""Count 400 km crossings by satellites launched since full laser-equipped batches began.

Run from this folder with Python 3.10+. Launch date is a proxy for generation:
the catalogue does not say which satellites carry working laser links.
"""
import csv

LASER_ERA = "2021-09-14"  # UTC launch date of the first full batch with laser links
EXPECTED = {"1": (192, 67, 67), "2": (414, 362, 345)}
LABEL = {"1": "10-30 Nov 2026", "2": "30 Nov-20 Dec 2026"}

with open("results/crossings.csv", newline="", encoding="utf-8-sig") as fp:
    rows = list(csv.DictReader(fp))

for window, expected in EXPECTED.items():
    crossed = [r for r in rows if r["window"] == window]
    later = [r for r in crossed if r["launch"] >= LASER_ERA]
    # pre_drop: altitude lost between 10 and 30 November, in km
    early = [r for r in later if float(r["pre_drop"]) >= 10]
    found = (len(crossed), len(later), len(early))
    if found != expected:
        raise SystemExit(f"Window {window}: expected {expected}, found {found}")
    print(f"{LABEL[window]}: {len(later)}/{len(crossed)} ({100 * len(later) / len(crossed):.1f}%) "
          f"launched on or after {LASER_ERA}; {len(early)} of them had dropped 10+ km by 30 Nov")
