"""Second calculation using range additions, full 41-point grid. No analysis imports."""

import csv, datetime as dt, gzip
from pathlib import Path
from fractions import Fraction

P = Path(__file__).resolve().parent


def read(day):
    v = P / "input" / ("satcat-" + day + ".csv.gz")
    if not v.exists():
        v = v.with_name("shift-" + v.name)
    res = {}
    with gzip.open(v, "rt") as f:
        for s in csv.reader(f):
            if (
                s[0].startswith("STARLINK")
                and s[3] == "PAY"
                and not s[8]
                and s[11]
                and s[12]
            ):
                # A threshold k is crossed for ceil(h_end) <= k < ceil(h_start).
                res[int(s[2])] = (
                    (int(s[11]) + int(s[12]) + 1) // 2,
                    dt.date.fromisoformat(s[6]),
                )
    return res


def under_five(start, end):
    return (
        end.year - start.year - int((end.month, end.day) < (start.month, start.day)) < 5
    )


def flows(x, y, day):
    end = dt.date.fromisoformat(day)
    delta = [[0, 0, 0] for _ in range(42)]
    for i in x.keys() & y.keys():
        hi, launch = x[i]
        lo = y[i][0]
        assert launch == y[i][1]
        hi = min(421, hi)
        lo = max(380, lo)
        if lo >= hi:
            continue
        for col, cond in enumerate(
            [True, under_five(launch, end), launch.year >= 2022]
        ):
            if cond:
                delta[lo - 380][col] += 1
                delta[hi - 380][col] -= 1
    for k in range(1, 41):
        delta[k] = [a + b for a, b in zip(delta[k], delta[k - 1])]
    return delta[:41]


def run():
    with (P / "results/grid.csv").open(encoding="utf-8-sig") as f:
        grid = {(int(t["shift_days"]), int(t["limit"])): t for t in csv.DictReader(f)}
    assert len(grid) == 328
    effects = []
    doubles = 0
    for shift in range(8):
        days = [
            (dt.date(2026, 12, 20) - dt.timedelta(days=d + shift)).isoformat()
            for d in [40, 20, 0]
        ]
        a, b, c = map(read, days)
        for k, (f, g) in enumerate(
            zip(flows(a, b, days[1]), flows(b, c, days[2])), 380
        ):
            row = grid[shift, k]
            assert days == [row[q] for q in ["first", "middle", "last"]]
            for w, seq in [("1", f), ("2", g)]:
                assert seq == [int(row[h + w]) for h in ["n", "lt5_", "young"]]
            effects.append(Fraction(g[1], g[0]) - Fraction(f[1], f[0]))
            doubles += int(g[0] >= 2 * f[0])
            if shift == 0 and k == 400:
                assert f == [192, 67, 67] and g == [414, 277, 277]
                for start, end, day, n in [
                    (a, b, days[1], (9657, 423)),
                    (b, c, days[2], (9575, 379)),
                ]:
                    dates = [
                        start[i][1]
                        for i in start.keys() & end.keys()
                        if start[i][0] > 400
                    ]
                    young = sum(
                        under_five(x, dt.date.fromisoformat(day)) for x in dates
                    )
                    assert (young, len(dates) - young) == n
    assert (
        min(effects) > 0
        and round(float(min(effects)) * 100, 1) == 8.2
        and doubles == 52
    )
    print(
        "Independent grid check OK:",
        len(effects),
        "higher under-five shares,",
        doubles,
        "doubled totals",
    )


if __name__ == "__main__":
    run()
