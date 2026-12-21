"""A catalogue-wide, paired-endpoint analysis. Does not use GCAT to select entries."""

import argparse, datetime as dt, gzip, json, re
from pathlib import Path
from audit import A, B, C, I, ROOT, alt, anchors, dump, gp, hashed, read_sat, sat
from statistics import median


def compact(data):
    # Reproducible subset for date shifts, retaining the original lines.
    r = gzip.decompress(data).splitlines(keepends=True)
    return r[0] + b"".join(
        z for z in r[1:] if z.startswith(b"STARLINK-") and not z.split(b",", 9)[8]
    )


def calculate(out, raw=None):
    out.mkdir(exist_ok=True, parents=True)
    t = {}
    for d in anchors:
        t[d] = read_sat(hashed(raw or I, d, sat(d)))

    def live(k):
        return {
            i: alt(r)
            for i, r in k.items()
            if not r["DECAY_DATE"] and r["APOGEE"] and r["PERIGEE"]
        }

    u = {d: live(t[d]) for d in anchors}
    for d in anchors:
        assert all(
            re.fullmatch(r"STARLINK-\d+(?: \[DTC\])?", t[d][i]["OBJECT_NAME"])
            for i in u[d]
        )

    def mm(d):
        data = hashed(raw or I, d, gp(d))
        res = {}
        for row in gzip.decompress(data).splitlines():
            if b"STARLINK-" not in row:
                continue
            r = json.loads(row)
            i = r["NORAD_CAT_ID"]
            s = r["src"]
            if i not in u[d] or s not in ("active", "starlink-supgp"):
                continue
            k = (s, i)
            if k not in res or r["EPOCH"] > res[k][0]:
                res[k] = (
                    r["EPOCH"],
                    1440 / r["MEAN_MOTION"],
                    r["OBJECT_NAME"],
                    r["OBJECT_ID"],
                )
        return res

    m = {d: mm(d) for d in anchors}
    rows = []
    summary = []
    periods = []
    limits = []
    seen = set()
    for j, (d1, d2) in enumerate([(A, B), (B, C)], 1):
        x, y = u[d1], u[d2]
        both = set(x) & set(y)
        assert all(
            t[d1][i][k] == t[d2][i][k]
            for i in both
            for k in ["OBJECT_ID", "LAUNCH_DATE", "OBJECT_NAME"]
        )

        def younger(i):
            return t[d1][i]["LAUNCH_DATE"] >= "2022-01-01"

        sub = {i for i in both if x[i] > 400 >= y[i]}
        assert not sub & seen
        seen |= sub
        limit = "2021" + d2[4:]
        risk = [i for i in both if x[i] > 400]
        assert {i for i in sub if younger(i)} == {
            i for i in sub if t[d1][i]["LAUNCH_DATE"] > limit
        }
        summary.append(
            dict(
                start=d1,
                finish=d2,
                available_start=len(x),
                available_finish=len(y),
                matched=len(both),
                above400_start=sum(h > 400 for h in x.values()),
                paired_above_lt5=sum(t[d1][i]["LAUNCH_DATE"] > limit for i in risk),
                paired_above_ge5=sum(t[d1][i]["LAUNCH_DATE"] <= limit for i in risk),
                above400_no_end=sum(x[i] > 400 for i in x if i not in y),
                down=len(sub),
                up=sum(x[i] <= 400 < y[i] for i in both),
                launched_2022plus=sum(map(younger, sub)),
                had_dropped10_by_nov30=sum(u[A][i] - u[B][i] >= 10 for i in sub),
                median_drop=median(x[i] - y[i] for i in sub),
            )
        )
        for k in [380, 390, 395, 399.5, 400, 400.5, 405, 410, 420]:
            for min_drop in [0, 10, 20] if k == 400 else [0]:
                q = {i for i in both if x[i] > k >= y[i] and x[i] - y[i] >= min_drop}
                limits.append(
                    dict(
                        window=j,
                        limit=k,
                        min_drop=min_drop,
                        down=len(q),
                        launched_2022plus=sum(map(younger, q)),
                    )
                )
        for i in sorted(sub):
            r = t[d1][i]
            line = dict(
                window=j,
                norad=i,
                name=r["OBJECT_NAME"],
                cospar=r["OBJECT_ID"],
                launch=r["LAUNCH_DATE"],
                h_nov10=u[A][i],
                h_nov30=u[B][i],
                h_dec20=u[C].get(i, ""),
                drop_window=x[i] - y[i],
                pre_drop=u[A][i] - u[B][i],
            )
            for src in ("starlink-supgp", "active"):
                k = (src, i)
                p = m[d1][k]
                q = m[d2][k]
                assert p[2] == q[2] == r["OBJECT_NAME"] and p[1] > q[1]
                line[src + "_period_shorter_s"] = round(60 * (p[1] - q[1]), 5)
                line[src + "_cospar_consistent"] = int(p[3] == q[3] == r["OBJECT_ID"])
            rows.append(line)
        for src in ("starlink-supgp", "active"):
            ids = [i for i in both if (src, i) in m[d1] and (src, i) in m[d2]]
            for k in [92.25, 92.5, 92.75]:
                r = {i for i in ids if m[d1][src, i][1] > k >= m[d2][src, i][1]}
                periods.append(
                    dict(
                        window=j,
                        source=src,
                        period_min=k,
                        matched=len(ids),
                        down=len(r),
                        launched_2022plus=sum(map(younger, r)),
                        also_in_400km=len(sub & r),
                    )
                )
    dump(out / "crossings.csv", rows)
    dump(out / "flows.csv", summary)
    dump(out / "height_sensitivity.csv", limits)
    dump(out / "period_sensitivity.csv", periods)
    print("Paired observations", summary)
    # Negative check. Move all three dates earlier in lockstep.
    shifts = []
    grid = []
    for shift in range(0, 8):
        s = [str(dt.date.fromisoformat(d) - dt.timedelta(days=shift)) for d in anchors]

        def project(d):
            if d in t:
                return t[d]
            v = (I / ("shift-" + sat(d))).read_bytes()
            if raw:
                assert compact(hashed(raw, d, sat(d))) == gzip.decompress(v)
            return read_sat(v)

        cat = [project(d) for d in s]
        a, b, c = map(live, cat)
        line = dict(shift_days=shift, first=s[0], middle=s[1], last=s[2])
        for num, (x, y) in enumerate([(a, b), (b, c)]):
            flow = {i for i in x.keys() & y.keys() if x[i] > 400 >= y[i]}
            line["down" + str(num + 1)] = len(flow)
            line["young" + str(num + 1)] = sum(
                cat[num][i]["LAUNCH_DATE"] >= "2022-01-01" for i in flow
            )
        shifts.append(line)
        for k in range(380, 421):
            row = dict(shift_days=shift, limit=k, first=s[0], middle=s[1], last=s[2])
            for num, (x, y) in enumerate([(a, b), (b, c)]):
                flow = {i for i in x.keys() & y.keys() if x[i] > k >= y[i]}
                five = "2021" + s[num + 1][4:]
                row["n" + str(num + 1)] = len(flow)
                row["young" + str(num + 1)] = sum(
                    cat[num][i]["LAUNCH_DATE"] >= "2022-01-01" for i in flow
                )
                row["lt5_" + str(num + 1)] = sum(
                    cat[num][i]["LAUNCH_DATE"] > five for i in flow
                )
                row["age_mismatches" + str(num + 1)] = sum(
                    (cat[num][i]["LAUNCH_DATE"] > five)
                    != (cat[num][i]["LAUNCH_DATE"] >= "2022")
                    for i in flow
                )
            grid.append(row)
    dump(out / "grid.csv", grid)
    dump(out / "date_sensitivity.csv", shifts)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--raw", type=Path)
    p.add_argument("--out", type=Path, default=ROOT / "recalculated")
    a = p.parse_args()
    if not __debug__:
        raise SystemExit("Do not disable assertions")
    calculate(a.out, a.raw)
