"""Assemble a self-contained English article and a chart for GitHub."""

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
R = ROOT / "results"


def rows(name):
    with (R / (name + ".csv")).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def dataset():
    counts = {}
    for row in rows("crossings"):
        counts.setdefault(row["launch"][:4], [0, 0])[int(row["window"]) - 1] += 1
    sats = []
    for row, heights in zip(rows("satellites"), rows("heights"), strict=True):
        assert row["norad"] == heights["norad"]
        sats.append(
            [
                int(row["norad"]),
                row["name"],
                [float(x) for x in list(heights.values())[1:]],
            ]
        )
    daily = [
        [r["day"], float(r["median_h_km"]), int(r["le400"])] for r in rows("daily")
    ]
    sats.sort(key=lambda x: int(x[1].split("-")[1].split()[0]))
    grid = {
        r["shift_days"]
        + "-"
        + r["limit"]: [[int(r["n1"]), int(r["lt5_1"])], [int(r["n2"]), int(r["lt5_2"])]]
        for r in rows("grid")
    }
    return dict(
        daily=daily,
        sats=sats,
        grid=grid,
        years=counts,
        csv=(R / "crossings.csv").read_text(encoding="utf-8-sig"),
    )


def chart(data):
    svg = [
        """<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="458" viewBox="0 0 1000 458" role="img" aria-labelledby="title desc">
<title id="title">Starlink satellites descending through 400 km</title>
<desc id="desc">The share of satellites younger than five years grew from 34.9 percent to 66.9 percent.</desc>
<rect width="1000" height="458" fill="#102f3a"/>
<g font-family="Arial, sans-serif" fill="#fcfbf7">
<text x="36" y="46" font-size="27" font-weight="bold">Starlink satellites descending through 400 km</text>
<circle cx="43" cy="80" r="6" fill="#ffad65"/><text x="58" y="86" font-size="18">Under five years old</text>
<rect x="254" y="74" width="11" height="11" fill="#77dcd0"/><text x="275" y="86" font-size="18">Five years or older</text>
<text x="962" y="86" text-anchor="end" fill="#c0d5d8" font-size="17">One symbol per satellite</text>"""
    ]
    for j, (n, young) in enumerate(data["grid"]["0-400"]):
        x = 36 + 488 * j
        date = ["10 to 30 November 2026", "30 November to 20 December 2026"][j]
        svg.extend(
            [
                f'<text x="{x}" y="135" font-size="19">{date}</text>',
                f'<text x="{x}" y="182" font-size="44" font-family="Georgia, serif">{n}</text>',
                f'<text x="{x}" y="387" font-size="19" font-weight="bold" fill="#ffad65">{young} under five ({young/n:.1%})</text>',
                f'<text x="{x+436}" y="387" font-size="18" fill="#77dcd0" text-anchor="end">{n-young} aged 5+</text>',
            ]
        )
        for i in range(n):
            a, b = x + 6 + 12.1 * (i % 36), 208 + 13 * (i // 36)
            svg.append(
                f'<circle cx="{a:.1f}" cy="{b}" r="4.5" fill="#ffad65"/>'
                if i < young
                else f'<rect x="{a-4:.1f}" y="{b-4}" width="8" height="8" fill="#77dcd0"/>'
            )
    svg.append(
        """<path d="M36 411 H961" stroke="#46727c"/><text x="36" y="438" font-size="16" fill="#c0d5d8">CelesTrak SATCAT via DODGE  /  Age measured at each interval’s end  /  Starlink Descent</text></g></svg>"""
    )
    return "\n".join(svg) + "\n"


def build(out):
    out.mkdir(exist_ok=True, parents=True)
    data = dataset()
    template = (ROOT / "story.template").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace(
        "<", r"\u003c"
    )
    (out / "report.html").write_bytes(
        template.replace("__STORY_DATA__", payload).encode()
    )
    (out / "crossings.svg").write_bytes(chart(data).encode())


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--out", type=Path, default=ROOT)
    build(p.parse_args().out)
