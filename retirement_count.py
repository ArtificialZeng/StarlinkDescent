"""Count Starlinks launched before laser-equipped batches, and date the newer group's descent.

Run from this folder with Python 3.10+. Only the standard library is needed. Dates are UTC.
"""
import csv
import gzip
from collections import Counter

LASER_ERA = "2021-09-14"  # launch date of the first full batch with laser links
ANNOUNCED = 1000          # "~1,000" in Starlink's 1 December 2026 notice


def read(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", newline="", encoding="utf-8-sig") as fp:
        return list(csv.DictReader(fp))


def older_in_orbit():
    """Heights on 30 November of payloads launched before LASER_ERA and not decayed."""
    return [(float(r["APOGEE"]) + float(r["PERIGEE"])) / 2
            for r in read("input/satcat-2026-11-30.csv.gz")
            if r["OBJECT_NAME"].startswith("STARLINK-") and r["OBJECT_TYPE"] == "PAY"
            and not r["DECAY_DATE"] and r["APOGEE"] and r["PERIGEE"] and r["LAUNCH_DATE"] < LASER_ERA]


def level_group():
    """Newer satellites that crossed 400 km after 30 November but held height on 10-16 November."""
    heights = {r.pop("norad"): {d: float(h) for d, h in r.items()} for r in read("results/heights.csv")}
    later = [r for r in read("results/crossings.csv") if r["window"] == "2" and r["launch"] >= LASER_ERA]
    level = [r for r in later
             if abs(heights[r["norad"]]["2026-11-16"] - heights[r["norad"]]["2026-11-10"]) <= 1]
    # Start = first daily snapshot at least 3 km below the 16 November height.
    starts = Counter()
    for r in level:
        h = heights[r["norad"]]
        starts[min(d for d in h if d > "2026-11-16" and h[d] <= h["2026-11-16"] - 3)] += 1
    return later, level, starts, [heights[r["norad"]] for r in level]


if __name__ == "__main__":
    old = older_in_orbit()
    bands = (sum(h <= 400 for h in old), sum(400 < h < 450 for h in old), sum(h >= 450 for h in old))
    later, level, starts, _ = level_group()
    before = sum(n for d, n in starts.items() if d < "2026-12-01")
    by_29 = sum(n for d, n in starts.items() if d <= "2026-11-29")
    found = (len(old), *bands, len(later), len(level), min(starts), starts[min(starts)], by_29, before, max(starts))
    expected = (537, 318, 160, 59, 362, 343, "2026-11-17", 26, 331, 332, "2026-12-05")
    if found != expected:
        raise SystemExit(f"expected {expected}\nfound    {found}")
    print(f"30 Nov 2026: {len(old)} Starlinks launched before {LASER_ERA} still in orbit")
    print(f"  at or below 400 km: {bands[0]}; between 400 and 450 km: {bands[1]}; 450 km or above: {bands[2]}")
    print(f"  shortfall against ~{ANNOUNCED}: about {round(ANNOUNCED - len(old), -1)}")
    print(f"Newer satellites crossing 400 km after 30 Nov: {len(later)}; level on 10-16 Nov: {len(level)}")
    print(f"  first descents seen {min(starts)} ({starts[min(starts)]}); {by_29} by 29 Nov; last {max(starts)}")
    print("  launch years:", dict(sorted(Counter(r["launch"][:4] for r in level).items())))
