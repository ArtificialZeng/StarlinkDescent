# Starlink Descent

[English](README.md) · [简体中文](README.zh-CN.md) · [AI4Science](https://github.com/ArtificialZeng/ArtificialZeng)

## Public data notes

**1 study · 2 records** · [Research index](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/research/README.md#field-starlinkdescent)

| Study | One reported finding | Records |
|---|---|---|
| [Payload disposal, active mass and object counts](studies/OrbitalIndicators/README.md) | The European Space Agency revised the range of annual success rates for clearing low Earth orbit within five years of mission end. Its May 2026 report put the highest annual rate in the decade at 65%. The September edition puts it at 35%. | [222](studies/OrbitalIndicators/README.md#r222) · [235](studies/OrbitalIndicators/README.md#r235) |

Gemini (Carbon, High) analysed public sources for these notes. The figures have not been independently recalculated for publication. Some records revisit the same data or report results from the cited authors.

## Starlink descent through 400 km

**Two in three Starlinks descending through 400 km were under five years old.** Between 30 November and 20 December 2026, 277 of the 414 satellites that crossed that line had been in orbit for less than five years. In the previous 20 days, 67 of 192 were that young. Their share rose from **34.9% to 66.9%**.

**Most were not from the oldest generation.** In the later period, **362 of 414 (87.4%)** were launched on or after 14 September 2021, when [full batches with laser links](https://spaceflightnow.com/2021/09/14/spacex-launches-first-full-batch-of-laser-equipped-starlink-satellites/) began. [See the count and its limits](#are-these-the-oldest-satellites).

**The older satellites cannot fill the announced retirement.** Starlink said on 1 December that it was retiring about 1,000. Only **537** launched before 14 September 2021 were still in orbit the day before. [See the count](#can-older-satellites-account-for-all-1000).

[Read the two-page PDF](report.pdf) · [Download the interactive report](https://github.com/ArtificialZeng/StarlinkDescent/raw/refs/heads/main/report.html) · [Read the article](press-en.md) · [Inspect all 606 crossings](results/crossings.csv)

![Each symbol represents one satellite. In the first 20 days, 67 of 192 crossings involved satellites under five. In the next 20 days the figure was 277 of 414.](crossings.svg)

## Payloads in the historical catalog

The four studies below cover reporting windows, dates and identities. A decay date alone cannot establish where an object landed.

| Study | One finding | Records |
| --- | --- | --- |
| [Reentry windows across UTC midnight](studies/ReentryWindows/README.md) | For 12–17 December 2026, the archive reports a spacecraft payload on each day with its time window inside one UTC date. A broader rule gives twelve days. | [1](studies/ReentryWindows/README.md#r054) |
| [Days with a payload decay record](studies/DecayCalendar/README.md) | In 2025, 343 days had a payload decay entry. Of those, 90 had only Starlink entries. Removing Starlink left 253 days and cut the longest run from 95 to 16 days. | [7](studies/DecayCalendar/README.md#r059) |
| [Where 671 Starlink entries fit in the satellite record](studies/PayloadHistory/README.md) | Starlink in 2025 and the entire payload catalog in 2023 each recorded 671 decay entries. The global count in 2024 was 1,085. | [4](studies/PayloadHistory/README.md#r077) |
| [Why a satellite flown in 2024 carries a 1998 date](studies/StationDates/README.md) | Of 390 entries paired by NORAD number, 371 had readable GCAT launch years. All 371 were 13–26 years later than the 1998 CelesTrak year. Nineteen remained unresolved. | [4](studies/StationDates/README.md#r079) |

[Browse all 103 records by field](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/research/README.md) · Reported findings retain the limits in each study. This edition adds no independent recalculation.

## From orbital crossings to catalog dates

| Study | Finding | Evidence |
| --- | --- | --- |
| [Reentry catalog](studies/ReturnLedger/README.md) | For 53 fixed dates, **4 of 136** payload records in the reference archive matched on the same date and **134** matched seven days later. Snapshot times vary. | [Data](studies/ReturnLedger/paired_lags.csv) · [Offline report](https://github.com/ArtificialZeng/StarlinkDescent/raw/refs/heads/main/studies/ReturnLedger/ReturnLedger.html) |

The catalog study covers Earth payloads across operators. A recorded decay date cannot establish when debris reached the ground. The 400 km study below tracks a separate orbital milestone.

## Most were already descending

On [1 December](https://www.space.com/space-exploration/satellites/spacex-is-bringing-1-000-of-its-starlink-satellites-back-down-to-earth), Starlink said it was directing about 1,000 satellites into controlled deorbit. Of the 414 that crossed 400 km in the later period, **396 had already dropped at least 10 km** between 10 and 30 November. The public statement did not list satellite IDs. Crossing 400 km cannot establish reentry, failure, or participation in that programme.

Take **Starlink 3324** (NORAD 50814), launched on 6 January 2022. Its catalogue altitude was 471 km on 10 November, 443 km on 30 November and 383.5 km on 20 December. To trace it, save [report.html](https://github.com/ArtificialZeng/StarlinkDescent/raw/refs/heads/main/report.html), open the file in a browser and choose STARLINK-3324 in the second chart. The charts, sliders and CSV export work offline.

## Are these the oldest satellites?

An analyst quoted in [press coverage](https://morningoverview.com/spacex-is-steering-about-1000-starlink-satellites-into-a-controlled-fall-back-to-earth/) suggested that Starlink is most likely retiring its oldest V1 satellites, which lack laser links. SpaceX has not named the models. The satellites that crossed 400 km show a different mix.

![Crossings by launch quarter in two 20-day periods. Satellites launched on or after 14 September 2021 made up 67 of 192 crossings, then 362 of 414.](launch-generation.svg)

| Interval, 2026 | Crossed 400 km | Launched on or after 14 Sep 2021 | Share |
| --- | ---: | ---: | ---: |
| 10–30 November | 192 | 67 | 34.9% |
| 30 November–20 December | 414 | 362 | **87.4%** |

**These may not be the satellites in the announcement.** Of the 362, **345 had already dropped at least 10 km** by 30 November, before [Starlink's 1 December notice](https://www.space.com/space-exploration/satellites/spacex-is-bringing-1-000-of-its-starlink-satellites-back-down-to-earth). They could be an early part of that retirement or a separate one.

- Launch date stands in for generation. The catalogue does not show which satellites carry working laser links.
- The cutoff was chosen after seeing the data. No satellite in either sample was launched between 27 May and 13 September 2021.
- Older satellites may cross 400 km at other times, so this mix does not describe everything being retired.

[`python3 launch_generation.py`](launch_generation.py) · [`python3 draw_launch_generation.py`](draw_launch_generation.py) · [PNG](launch-generation.png)

## Can older satellites account for all 1,000?

No. On 30 November 2026, the day before the notice, **537** Starlinks launched before 14 September 2021 were still in orbit. Of those, **318** were already at or below 400 km. Even if every one belonged to the programme, about **460** of the roughly 1,000 would have to come from later launches.

![About 1,000 satellites are to be retired. Older satellites in orbit total 537: 318 at or below 400 km, 160 between 400 and 450 km, and 59 at 450 km or above.](retirement-gap.svg)

**Many newer satellites started down before the notice.** Of the 362 newer satellites that crossed 400 km after 30 November, 343 held their height to within 1 km from 10 to 16 November. The first 26 had fallen at least 3 km by 17 November, and 331 had done so by 29 November.

![Heights of the 343 satellites. The median holds at 471 km until 19 November, then falls to 381 km by 20 December.](retirement-start.svg)

- Older satellites could still make up more than half of the 1,000. The count rules out all of them being older.
- Starlink has not published satellite IDs, so nothing here shows that the 343 belong to the 1,000.
- The 343 were selected because they reached 400 km or below by 20 December. They do not represent every newer satellite.
- The notice said Starlink was "commanding" the satellites down. An earlier start does not contradict it.

[`python3 retirement_count.py`](retirement_count.py) · [`python3 draw_retirement.py`](draw_retirement.py) · PNG: [count](retirement-gap.png), [heights](retirement-start.png)

## Two questions that change the interpretation

**Which group crossed more often?** Most crossings in the later period involved younger satellites, but far more of them started above the line. Among matched satellites above 400 km on 30 November, the crossing rate was **2.9%** for younger spacecraft (277 of 9,575) and **36.1%** for older ones (137 of 379). Hardware, altitude and retirement schedules vary across these groups.

**Did crossings double?** In the main comparison, yes. Moving all dates back a week flips the direction, from 279 to 258. Counts at least doubled in just 52 of [328 overlapping comparisons](results/grid.csv). The share under five rose in **all 328**, by at least 8.2 percentage points. The comparisons cover 41 altitude thresholds and eight sets of dates in the same part of 2026.

## Reproduce the findings

Clone or [download the repository](https://github.com/ArtificialZeng/StarlinkDescent/archive/refs/heads/main.zip). From its root, run the following command with Python 3.10 or later. Only the standard library is required.

~~~sh
python3 check.py
~~~

The check runs offline. It verifies file digests, recounts individual satellite IDs in SQLite, reproduces all 14 result files, checks the 328 comparisons with a second algorithm, and rebuilds the interactive report and the chart above. The PDF is a print export, covered by its checksum.

| To check | Open |
| --- | --- |
| Which satellites counted and why | [Methods](METHODS.md) · [Sources and credits](SOURCES.md) |
| Counts, denominators and launch dates | [Two windows](results/flows.csv) · [Individual crossings](results/crossings.csv) |
| How results depend on the definition | [Dates](results/date_sensitivity.csv) · [Heights](results/height_sensitivity.csv) · [Orbital periods](results/period_sensitivity.csv) |
| The separate group of 904 satellites | [Catalogue matches](results/satellites.csv) · [39 snapshots](results/heights.csv) · [Identifiers](results/id_differences.csv) |
| Source files and archive checks | [Provenance](input/provenance.json) · [Manifests](input/manifests/) · [Checksums](SHA256SUMS) |

Orbital records from [CelesTrak](https://celestrak.org/) via [DODGE](https://github.com/GautamTalksDev/dodge/releases). Object status data from [GCAT, J. McDowell](https://planet4589.org/space/gcat/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). All dates UTC.

## Does one launch explain the shift?

Removing each of the 109 launch batches in turn leaves an increase of **28.34 to 36.68 percentage points** in the share younger than five years. At the end of each window the full-sample increase is 32.01 points. Using ages at the beginning instead raises it to 42.64 points because 44 satellites turned five during the later window. The comparison describes the crossing sample only.

[`python3 launch_batches.py`](launch_batches.py)
