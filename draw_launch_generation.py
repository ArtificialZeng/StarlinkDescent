"""Draw launch-generation.svg and launch-generation.zh-CN.svg from results/crossings.csv.

Run from this folder with Python 3.10+. Only the standard library is needed.
"""
import csv
from collections import Counter
from html import escape

LASER_ERA = "2021-09-14"
OLD, NEW = "#f47230", "#257de0"
INK, MUTED, GRID = "#191919", "#666666", "#e4e4e4"
W, H = 1600, 900
LEFT, RIGHT, YMAX, PLOT_H = 90, 1180, 80, 210
BASES = (430, 730)  # baseline of each panel
QUARTERS = [f"{y}Q{q}" for y in range(2020, 2026) for q in range(1, 5)]
SLOT = (RIGHT - LEFT) / len(QUARTERS)

TEXT = {
    "en": {
        "font": "Inter, 'Helvetica Neue', Arial, sans-serif",
        "title": "87% of Starlinks that recently dropped past 400 km date from the laser era",
        "sub": "Satellites moving from above 400 km to 400 km or below, by launch quarter",
        "old": "Launched before 14 Sep 2021",
        "new": "Launched on or after 14 Sep 2021, when full laser-equipped batches began",
        "windows": ("10–30 November 2026", "30 November–20 December 2026"),
        "of": "{n} of {total} from the laser era",
        "notes": (
            "345 of the 362 had already dropped 10+ km by 30 November, before Starlink’s 1 December deorbit notice. They may be a separate retirement.",
            "Launch date stands in for generation; it does not confirm working laser links. Crossing 400 km does not prove failure or reentry.",
            "Data: CelesTrak via DODGE; GCAT, J. McDowell (CC BY 4.0). Analysis: github.com/ArtificialZeng/StarlinkDescent",
        ),
        "file": "launch-generation.svg",
    },
    "zh": {
        "font": "'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', sans-serif",
        "title": "近期降过 400 公里的星链卫星，87% 来自激光链路时代",
        "sub": "由 400 公里以上降至该高度或以下的卫星，按发射季度统计",
        "old": "2021 年 9 月 14 日之前发射",
        "new": "2021 年 9 月 14 日或以后发射，整批激光卫星自此开始升空",
        "windows": ("2026 年 11 月 10 日至 30 日", "2026 年 11 月 30 日至 12 月 20 日"),
        "of": "{total} 颗中有 {n} 颗属激光时代",
        "notes": (
            "362 颗中有 345 颗在 11 月 30 日前已下降至少 10 公里，早于星链 12 月 1 日的离轨公告，可能属于另一次退役。",
            "发射日期只代表卫星世代，不能证明激光链路正常。越过 400 公里不等于故障或重返大气层。",
            "数据：CelesTrak（经 DODGE 归档）；GCAT，J. McDowell（CC BY 4.0）。分析：github.com/ArtificialZeng/StarlinkDescent",
        ),
        "file": "launch-generation.zh-CN.svg",
    },
}


def quarter(day):
    return f"{day[:4]}Q{(int(day[5:7]) - 1) // 3 + 1}"


def text(x, y, value, size, fill=INK, weight=400, anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(value)}</text>')


def bar(x, base, width, height, fill):
    r = min(4, height)
    top = base - height
    return (f'<path d="M{x:.2f} {base}V{top + r:.2f}Q{x:.2f} {top:.2f} {x + r:.2f} {top:.2f}'
            f'H{x + width - r:.2f}Q{x + width:.2f} {top:.2f} {x + width:.2f} {top + r:.2f}V{base}Z" fill="{fill}"/>')


def draw(rows, t):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
           f'aria-labelledby="t d" font-family="{t["font"]}">',
           f'<title id="t">{escape(t["title"])}</title>', f'<desc id="d">{escape(t["sub"])}</desc>',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
           text(60, 70, t["title"], 40, weight=700), text(60, 112, t["sub"], 24, MUTED),
           f'<rect x="60" y="139" width="18" height="18" rx="4" fill="{OLD}"/>', text(88, 155, t["old"], 21),
           f'<rect x="440" y="139" width="18" height="18" rx="4" fill="{NEW}"/>', text(468, 155, t["new"], 21)]
    for window, base, label in zip("12", BASES, t["windows"]):
        crossed = [r["launch"] for r in rows if r["window"] == window]
        later = [d for d in crossed if d >= LASER_ERA]
        # No launch in the data falls in 2021Q3 before the cutoff, so no quarter mixes both groups.
        assert not any("2021-07-01" <= d < LASER_ERA for d in crossed)
        counts = Counter(map(quarter, crossed))
        assert set(counts) <= set(QUARTERS) and max(counts.values()) <= YMAX
        for tick in (0, 40, 80):
            y = base - PLOT_H * tick / YMAX
            out.append(f'<line x1="{LEFT}" x2="{RIGHT}" y1="{y:g}" y2="{y:g}" stroke="{MUTED if tick == 0 else GRID}"/>')
            out.append(text(LEFT - 12, y + 6, str(tick), 18, MUTED, anchor="end"))
        peak = {max((q for q in counts if (q >= "2021Q3") == era), key=counts.get) for era in (False, True)}
        for i, q in enumerate(QUARTERS):
            x = LEFT + i * SLOT
            if counts[q]:
                height = PLOT_H * counts[q] / YMAX
                out.append(bar(x + 8, base, SLOT - 16, height, NEW if q >= "2021Q3" else OLD))
                if q in peak:
                    out.append(text(x + SLOT / 2, base - height - 8, str(counts[q]), 18, anchor="middle"))
            if i % 4 == 0:
                out.append(f'<line x1="{x:g}" x2="{x:g}" y1="{base}" y2="{base + 8}" stroke="{MUTED}"/>')
                out.append(text(x + 2 * SLOT, base + 28, q[:4], 19, MUTED, anchor="middle"))
        out += [text(1220, base - 158, label, 21, weight=600),
                text(1220, base - 72, f"{100 * len(later) / len(crossed):.1f}%", 76, weight=700),
                text(1220, base - 34, t["of"].format(n=len(later), total=len(crossed)), 22, MUTED)]
    out += [text(60, 806 + 30 * i, note, 19, INK if i == 0 else MUTED) for i, note in enumerate(t["notes"])]
    return "\n".join(out + ["</svg>", ""])


with open("results/crossings.csv", newline="", encoding="utf-8-sig") as fp:
    data = list(csv.DictReader(fp))
for t in TEXT.values():
    with open(t["file"], "w", encoding="utf-8", newline="\n") as fp:
        fp.write(draw(data, t))
    print("Wrote", t["file"])
