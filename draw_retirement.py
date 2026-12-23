"""Draw the two retirement charts, in English and Chinese, from the counts in retirement_count.py.

Run from this folder with Python 3.10+. Only the standard library is needed.
"""
from datetime import date
from html import escape
from statistics import quantiles

from retirement_count import ANNOUNCED, level_group, older_in_orbit

INK, MUTED, GRID, RED = "#191919", "#666666", "#e4e4e4", "#b42318"
DARK, MID, LIGHT, BAND = "#1c5cab", "#5598e7", "#b7d3f6", "#cde2fb"
FONT = {"en": "Inter, 'Helvetica Neue', Arial, sans-serif",
        "zh": "'Noto Sans CJK SC', 'PingFang SC', 'Microsoft YaHei', sans-serif"}
SOURCE = {"en": "Data: CelesTrak via DODGE; GCAT, J. McDowell (CC BY 4.0). Analysis: github.com/ArtificialZeng/StarlinkDescent",
          "zh": "数据：CelesTrak（经 DODGE 归档）；GCAT，J. McDowell（CC BY 4.0）。分析：github.com/ArtificialZeng/StarlinkDescent"}
GAP = {
    "en": ("The older Starlinks cannot account for all of the ~1,000 being retired",
           "Satellites launched before 14 Sep 2021 and still in orbit on 30 November 2026, the day before the notice",
           "To be retired", "Older, in orbit", "about 1,000", "at or below 400 km", "400–450 km", "450 km or above: {}",
           "{} in total", "about {} short", "14 Sep 2021 is when full laser-equipped batches began. Launch date does not confirm working laser links."),
    "zh": ("仅靠老卫星，凑不齐要退役的约 1,000 颗星链",
           "2021 年 9 月 14 日之前发射、2026 年 11 月 30 日（公告前一天）仍在轨的卫星",
           "公告要退役的", "仍在轨的老卫星", "约 1,000 颗", "400 公里或以下", "400–450 公里", "450 公里及以上：{}",
           "共 {} 颗", "至少还差约 {} 颗", "整批配备激光链路的卫星自 2021 年 9 月 14 日开始升空。发射日期不能证明激光链路正常。"),
}
FALL = {
    "en": ("Most began descending before Starlink’s 1 December notice",
           "Height in km of 343 satellites launched since 14 Sep 2021 that were level on 10–16 November",
           ("17 Nov", "first descents"), ("1 Dec", "Starlink notice"), "Median", "Middle 80%",
           "All 343 were chosen because they reached 400 km or below by 20 December. No snapshots for 2–3 December.",
           lambda d: f"{d.day} {d:%b}"),
    "zh": ("公告发布之前，这批较新的星链大多已开始下降",
           "343 颗卫星的高度（公里）。均发射于 2021 年 9 月 14 日或以后，11 月 10 日至 16 日高度基本不变",
           ("11 月 17 日", "首批开始下降"), ("12 月 1 日", "星链公告"), "中位数", "中间 80%",
           "这 343 颗按“截至 12 月 20 日已降到 400 公里或以下”选出。12 月 2 日至 3 日没有快照。",
           lambda d: f"{d.month}/{d.day}"),
}


def text(x, y, value, size, fill=INK, weight=400, anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}">{escape(value)}</text>')


def rect(x, y, w, h, fill):
    return f'<rect x="{x:.1f}" y="{y:g}" width="{w:.1f}" height="{h:g}" fill="{fill}"/>'


def line(x1, y1, x2, y2, stroke, width=1, dash=""):
    extra = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{width}"{extra}/>'


def save(name, lang, height, title, sub, body):
    head = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="{height}" viewBox="0 0 1600 {height}" '
            f'role="img" aria-labelledby="t d" font-family="{FONT[lang]}">',
            f'<title id="t">{escape(title)}</title>', f'<desc id="d">{escape(sub)}</desc>',
            rect(0, 0, 1600, height, "#ffffff"), text(60, 70, title, 40, weight=700), text(60, 112, sub, 24, MUTED)]
    path = f"{name}{'' if lang == 'en' else '.zh-CN'}.svg"
    with open(path, "w", encoding="utf-8", newline="\n") as fp:
        fp.write("\n".join(head + body + ["</svg>", ""]))
    print("Wrote", path)


def gap(lang, old):
    title, sub, a, b, thousand, low, mid, high, total, short, note = GAP[lang]
    counts = (sum(h <= 400 for h in old), sum(400 < h < 450 for h in old), sum(h >= 450 for h in old))
    x0, k = 320, 1.2
    out = [text(300, 217, a, 24, MUTED, anchor="end"), rect(x0, 165, ANNOUNCED * k, 86, "#d3d8de"),
           text(x0 + ANNOUNCED * k / 2, 217, thousand, 28, weight=700, anchor="middle"),
           text(300, 372, b, 24, MUTED, anchor="end")]
    x = x0
    for n, fill, label, ink in zip(counts, (DARK, MID, LIGHT), (low, mid, ""), ("#ffffff", "#0b1f3a", INK)):
        out.append(rect(x, 320, n * k - 3, 86, fill))
        if label:
            out += [text(x + n * k / 2, 356, label, 21, ink, anchor="middle"),
                    text(x + n * k / 2, 386, str(n), 24, ink, 700, "middle")]
        x += n * k
    middle = x - counts[2] * k / 2
    end = x0 + ANNOUNCED * k
    out += [line(middle, 408, middle, 432, MUTED), text(middle, 458, high.format(counts[2]), 21, anchor="middle"),
            text(x + 14, 372, total.format(len(old)), 26, weight=700), line(x + 160, 363, end, 363, RED, 3, "14 10"),
            text((x + 160 + end) / 2, 346, short.format(round(ANNOUNCED - len(old), -1)), 26, RED, 700, "middle"),
            text(60, 515, note, 19), text(60, 545, SOURCE[lang], 19, MUTED)]
    save("retirement-gap", lang, 570, title, sub, out)


def fall(lang, heights):
    title, sub, first, notice, median, band, note, fmt = FALL[lang]
    days = [date.fromisoformat(d) for d in heights[0]]
    X = lambda d: 120 + (d - days[0]).days * 1400 / (days[-1] - days[0]).days
    Y = lambda h: 670 - (h - 340) * 460 / 160
    stats = [quantiles([h[d.isoformat()] for h in heights], n=10) for d in days]
    out = []
    cut = days.index(date(2026, 12, 1)) + 1  # break at the two missing snapshots
    for part in (slice(0, cut), slice(cut, None)):
        pts = list(zip(days[part], stats[part]))
        edge = [(X(d), Y(q[8])) for d, q in pts] + [(X(d), Y(q[0])) for d, q in reversed(pts)]
        out.append(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in edge)}Z" fill="{BAND}"/>')
        out.append(f'<path d="M{"L".join(f"{X(d):.1f} {Y(q[4]):.1f}" for d, q in pts)}" fill="none" stroke="{DARK}" stroke-width="4"/>')
    grid = []
    for h in (340, 380, 400, 420, 460, 500):
        grid += [line(120, Y(h), 1520, Y(h), MUTED if h == 400 else GRID, 1.5 if h == 400 else 1, "8 6" if h == 400 else ""),
                 text(106, Y(h) + 7, str(h), 20, MUTED, anchor="end")]
    for i in range(0, 41, 7):
        d = date.fromordinal(days[0].toordinal() + i)
        grid.append(text(X(d), 706, fmt(d), 20, MUTED, anchor="middle"))
    for d, words, anchor, shift in ((date(2026, 11, 17), first, "end", -12), (date(2026, 12, 1), notice, "start", 12)):
        out += [line(X(d), 170, X(d), 670, RED, 2), text(X(d) + shift, 190, words[0], 22, RED, 700, anchor),
                text(X(d) + shift, 217, words[1], 22, RED, 400, anchor)]
    out += [text(140, Y(474), median, 22, DARK, 700), text(X(date(2026, 12, 9)), Y(434), band, 21, MUTED),
            text(60, 755, note, 19), text(60, 785, SOURCE[lang], 19, MUTED)]
    save("retirement-start", lang, 810, title, sub, grid + out)


old, group = older_in_orbit(), level_group()[3]
for language in ("en", "zh"):
    gap(language, old)
    fall(language, group)
