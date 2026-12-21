"""Rebuild the Starlink December 2026 story. Python 3.10+, standard library only.
Run from any directory. Optional --raw PATH uses the unabridged DODGE releases.
No orbit propagation, network requests or date interpolation in this script.
"""

import argparse, csv, datetime as dt, gzip, hashlib, io, json, re
from pathlib import Path
from statistics import median as med
from collections import Counter

ROOT = Path(__file__).resolve().parent
I = ROOT / "input"
D = [
    str(dt.date(2026, 11, 10) + dt.timedelta(days=k))
    for k in range(41)
    if k not in (22, 23)
]
A, B, C = D[0], D[20], D[-1]
anchors = (A, B, C)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sat(d):
    return f"satcat-{d}.csv.gz"


def gp(d):
    return f"gp-{d}.ndjson.gz"


def manifest(d):
    return f"manifest-{d}.json"


def loadcat():
    raw = gzip.decompress((I / "currentcat.tsv.gz").read_bytes())
    assert (
        sha(raw)
        == json.loads((I / "provenance.json").read_text())["currentcat.tsv"]["sha256"]
    )
    t = raw.decode().splitlines()
    assert t[1].startswith("# Updated 2026 Dec 20")
    g = {}
    for r in csv.DictReader([t[0]] + t[2:], delimiter="\t", quoting=csv.QUOTE_NONE):
        if (
            r["Name"].startswith("Starlink ")
            and r["Type"].startswith("P")
            and r["Type"][7:8] == "R"
            and r["ExpandedStatus"].strip() == "In Earth orbit"
        ):
            i = int(r["Satcat"])
            assert i not in g
            g[i] = r
    return g


def hashed(path, d, n):
    x = json.loads((I / "manifests" / manifest(d)).read_bytes())
    data = (path / n).read_bytes()
    assert x["day"] == d and sha(data) == x["files"][n]["sha256"], n
    return data


def subset(data, ids, kind):
    z = gzip.decompress(data).splitlines(keepends=True)
    if kind == "sat":
        return z[0] + b"".join(
            s
            for s in z[1:]
            if s.startswith(b"STARLINK-") and int(s.split(b",", 3)[2]) in ids
        )
    return b"".join(
        s for s in z if b"STARLINK-" in s and json.loads(s)["NORAD_CAT_ID"] in ids
    )


def read_sat(data):
    t = io.StringIO(gzip.decompress(data).decode("utf-8-sig"))
    out = {}
    for r in csv.DictReader(t):
        if r["OBJECT_TYPE"] == "PAY" and r["OBJECT_NAME"].startswith("STARLINK-"):
            i = int(r["NORAD_CAT_ID"])
            assert i not in out
            out[i] = r
    return out


def alt(r):
    assert not r["DECAY_DATE"] and r["ORBIT_CENTER"] == "EA"
    return (int(r["APOGEE"]) + int(r["PERIGEE"])) / 2


def read_gp(data, ids, base):
    # Within one UTC release take the latest epoch independently in each feed.
    u = {}
    for s in gzip.decompress(data).splitlines():
        if b"STARLINK-" not in s:
            continue
        r = json.loads(s)
        i = r["NORAD_CAT_ID"]
        key = (i, r["src"])
        if i not in ids or key[1] not in ("active", "starlink-supgp"):
            continue
        assert r["OBJECT_NAME"] == base[i]["OBJECT_NAME"], (i, r["OBJECT_NAME"])
        if key not in u or u[key]["EPOCH"] < r["EPOCH"]:
            u[key] = r
    return u


def dump(path, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        wr.writeheader()
        wr.writerows(rows)


def run(out, raw=None):
    out.mkdir(parents=True, exist_ok=True)
    g = loadcat()
    assert len(g) == 907
    for d, prev in zip(D, D[1:]):
        x = json.loads((I / "manifests" / manifest(prev)).read_bytes())
        if prev == "2026-12-04":
            assert x["previous"] is None
        else:
            assert x["previous"]["day"] == d and x["previous"]["sha256"] == sha(
                (I / "manifests" / manifest(d)).read_bytes()
            )
    cats = {d: read_sat(hashed(raw or I, d, sat(d))) for d in anchors}
    last = cats[C]
    excluded = []
    ids = []
    for i in sorted(g):
        r = last[i]
        assert (
            r["OBJECT_ID"] == g[i]["Piece"]
            and r["OBJECT_NAME"].split(" ")[0] == "STARLINK-" + g[i]["Name"].split()[1]
        )
        if r["DECAY_DATE"]:
            excluded.append(
                dict(
                    norad=i,
                    name=r["OBJECT_NAME"],
                    satcat_decay=r["DECAY_DATE"],
                    gcat_orbit_date=g[i]["ODate"].strip(),
                )
            )
        else:
            assert g[i]["ODate"].strip() == "2026 Dec 20"
            ids.append(i)
    assert len(ids) == 904 and len(excluded) == 3
    dump(out / "excluded.csv", excluded)
    idset = set(ids)

    def part(d, kind):
        n = (sat if kind == "sat" else gp)(d)
        b = (I / ("selected-" + n)).read_bytes()
        if raw:
            assert subset(hashed(raw, d, n), idset, kind) == gzip.decompress(b), n
        return b

    height = {i: {} for i in ids}
    for d in D:
        cat = cats[d] if d in anchors else read_sat(part(d, "sat"))
        for i in ids:
            for k in ["OBJECT_ID", "OBJECT_NAME", "LAUNCH_DATE"]:
                assert cat[i][k] == last[i][k]
            height[i][d] = alt(cat[i])
    feeds = {d: read_gp(part(d, "gp"), idset, last) for d in anchors}
    results = []
    motion = []
    diff = []
    for i in ids:
        h = height[i]
        r = last[i]
        a, b, c = [h[d] for d in anchors]
        cross = b > 400 and c <= 400
        results.append(
            dict(
                norad=i,
                name=r["OBJECT_NAME"],
                cospar=r["OBJECT_ID"],
                launch_utc=r["LAUNCH_DATE"],
                gcat_type=g[i]["Type"].strip(),
                h_nov10=a,
                h_nov30=b,
                h_dec20=c,
                drop_pre_km=a - b,
                drop_40d_km=a - c,
                pre_ge10=int(a - b >= 10),
                cross400=int(cross),
                band450_490_to400=int(450 <= a <= 490 and c <= 400),
            )
        )
        for src in ("active", "starlink-supgp"):
            obs = [feeds[d][i, src] for d in anchors]
            x, y, z = [q["MEAN_MOTION"] for q in obs]
            if any(q["OBJECT_ID"] != r["OBJECT_ID"] for q in obs):
                diff.append(
                    dict(
                        norad=i,
                        name=r["OBJECT_NAME"],
                        satcat=r["OBJECT_ID"],
                        source=src,
                        other="|".join(q["OBJECT_ID"] for q in obs),
                        drop_pre_km=a - b,
                    )
                )
            assert x < z and (a - b < 10 or y - x > 0.02)
            motion.append(
                dict(
                    norad=i,
                    source=src,
                    epoch1=obs[0]["EPOCH"],
                    n1=x,
                    epoch2=obs[1]["EPOCH"],
                    n2=y,
                    epoch3=obs[2]["EPOCH"],
                    n3=z,
                    delta_pre=round(y - x, 8),
                    delta_full=round(z - x, 8),
                    period_decrease_s=round(86400 / x - 86400 / z, 6),
                )
            )
    dump(out / "satellites.csv", results)
    dump(out / "heights.csv", [dict(norad=i, **height[i]) for i in ids])
    dump(out / "motion.csv", motion)
    dump(out / "id_differences.csv", diff)
    daily = []
    for d in D:
        vals = [height[i][d] for i in ids]
        daily.append(
            dict(
                day=d,
                n=len(vals),
                median_h_km=med(vals),
                le400=sum(x <= 400 for x in vals),
                down_ge10=sum(height[i][A] - height[i][d] >= 10 for i in ids),
            )
        )
    dump(out / "daily.csv", daily)
    years = []
    for year in sorted(set(t["launch_utc"][:4] for t in results)):
        rows = [t for t in results if t["launch_utc"][:4] == year]
        years.append(
            dict(
                year=year,
                n=len(rows),
                early=sum(t["pre_ge10"] for t in rows),
                cross=sum(t["cross400"] for t in rows),
            )
        )
    dump(out / "years.csv", years)
    # Reverse the selection: use heights alone first. Require Earth payload, no decay.
    sets = {
        d: {
            i
            for i, r in cats[d].items()
            if not r["DECAY_DATE"] and r["APOGEE"] and r["PERIGEE"]
        }
        for d in anchors
    }
    common = set.intersection(*sets.values())
    controls = common - idset
    band = {i for i in sets[A] if 450 <= alt(cats[A][i]) <= 490}

    def h(i, d):
        return alt(cats[d][i])

    take = {i for i in band & common if h(i, C) <= 400}
    assert take <= idset and len(take) == 372

    def early(i):
        return h(i, A) - h(i, B) >= 10

    diffids = {d["norad"] for d in diff}
    assert len(diffids) == 4 and not (take & diffids)
    cross = {i for i in ids if h(i, B) > 400 >= h(i, C)}
    meta = dict(
        gcat=len(g),
        included=len(ids),
        dates=len(D),
        n_heights=len(D) * len(ids),
        net_pre={
            k: sum(h(i, A) - h(i, B) >= k for i in ids)
            for k in [5, 10, 15, 20, 30, 40, 50]
        },
        net_40={
            k: sum(h(i, A) - h(i, C) >= k for i in ids) for k in [5, 10, 20, 30, 50]
        },
        median_pre=med(h(i, A) - h(i, B) for i in ids),
        median_full=med(h(i, A) - h(i, C) for i in ids),
        cross400=len(cross),
        cross400_early=sum(map(early, cross)),
        cross400_2022plus=sum(last[i]["LAUNCH_DATE"] >= "2022" for i in cross),
        age_lt5=sum(last[i]["LAUNCH_DATE"] > "2021-12-20" for i in ids),
        matched_strict=len(ids) - len(diffids),
        early_strict=sum(map(early, idset - diffids)),
        control=len(controls),
        control_early=sum(map(early, controls)),
        band_n=len(band),
        band_missing=len(band - common),
        band_hit=len(take),
        band_early=sum(map(early, take)),
        supgp_period_delta_s=med(
            t["period_decrease_s"] for t in motion if t["source"] == "starlink-supgp"
        ),
        date_check={
            x + " to " + y: sum(height[i][x] - height[i][y] >= 10 for i in ids)
            for x in D[:3]
            for y in D[18:21]
        },
        thresholds={
            k: [
                sum(h(i, B) <= k for i in ids),
                sum(h(i, C) <= k for i in ids),
                sum(h(i, B) > k >= h(i, C) and early(i) for i in ids),
            ]
            for k in [390, 400, 410, 420]
        },
    )
    (out / "summary.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf8"
    )
    print(
        "OK",
        len(ids),
        "satellites,",
        meta["net_pre"][10],
        "early drops,",
        len(cross),
        "crossings",
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument(
        "--raw", type=Path, help="Directory of full DODGE files, for extraction check"
    )
    p.add_argument("--out", type=Path, default=ROOT / "recalculated")
    args = p.parse_args()
    if not __debug__:
        raise SystemExit("Do not disable assertions with -O")
    run(args.out, args.raw)
