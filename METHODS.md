# How we counted Starlink descents

**Study date** 21 December 2026 · **Data through** 20 December 2026 · **Time standard** UTC

The first analysis starts with all eligible Starlink satellites in the catalogue and counts crossings between two dates. A separate analysis starts with a group classified as lowering their orbits on 20 December and traces their earlier heights. The groups overlap. Adding their counts would double-count many satellites.

## 1. The two 20-day intervals

[Starlink’s 1 December announcement](SOURCES.md#context-and-previous-reporting) provides a date for comparison. We used the last full UTC day before it, 30 November, as the shared endpoint. Going 20 days in either direction gives 10 November and 20 December. Each date refers to a catalogue archive. Updates can lag, and the underlying orbital elements have their own epochs.

We kept CelesTrak SATCAT payloads (type PAY) whose names begin with STARLINK-, with no recorded decay date and both apogee and perigee heights available. We matched NORAD catalogue numbers across each pair of dates and checked names, international designators and launch dates. For each satellite, the altitude proxy in kilometres is

~~~text
h = (apogee height + perigee height) / 2
~~~

Both input heights are whole kilometres. This midpoint can fall on a half kilometre. It approximates orbital altitude and cannot supply an instantaneous position or a collision-risk estimate.

We counted a downward crossing if the starting height exceeded 400 km and the ending height was at or below 400 km. The line lies between the two main [Starlink operating bands](https://space-safety.starlink.com/docs/space-safety-articles/constellation_altitudes/). Each satellite can contribute at most once per interval. The comparison misses intermediate reversals and cannot date a crossing, a command, service termination or reentry.

| [Catalogue totals](results/flows.csv) | 10–30 Nov | 30 Nov–20 Dec |
| --- | ---: | ---: |
| Matched at both ends | 11,158 | 11,142 |
| Matched and starting above 400 km | 10,080 | 9,954 |
| Above 400 km at the start but missing an end height | 0 | 3 |
| Downward crossings | 192 | 414 |
| Upward crossings, counted separately | 69 | 52 |
| Downward crossings by satellites under five | 67 | 277 |
| Downward crossings by satellites aged five or more | 125 | 137 |

In [crossings.csv](results/crossings.csv), window 1 is the first interval and window 2 is the second. The two lists contain 606 distinct NORAD IDs. The column pre_drop always measures height on 10 November minus height on 30 November. Filter for window 2 and pre_drop of at least 10 km to recover 396 satellites. A blank final height for STARLINK-2237 reflects its recorded reentry by 20 December.

## 2. Age, launch year and denominators

Age is measured from the UTC launch date to the end of each interval. A satellite on its fifth anniversary is in the older group. Starlink measures design service life from arrival at operational altitude. These dates can differ.

For the 606 primary crossings, the under-five group coincides exactly with launches from 2022 onward. This equivalence can break when dates or thresholds move. In [grid.csv](results/grid.csv), lt5_1 and lt5_2 always use calendar age. The columns young1 and young2 always denote the fixed launch cohort from 2022 onward. The interactive chart uses calendar age. The increase of 210 out of 222 uses fixed launch years.

| Launch year | 10–30 Nov | 30 Nov–20 Dec | Change |
| --- | ---: | ---: | ---: |
| 2020 | 16 | 4 | −12 |
| 2021 | 109 | 133 | +24 |
| 2022 | 59 | 213 | +154 |
| 2023 | 5 | 35 | +30 |
| 2024 | 2 | 25 | +23 |
| 2025 | 1 | 4 | +3 |
| **All** | **192** | **414** | **+222** |

The share of crossings by younger satellites in the second interval is 277/414. A different question asks how many satellites in each age group crossed. Of the matched satellites starting above 400 km, 277/9,575 younger satellites and 137/379 older ones crossed. Starting heights, hardware, orbital planes and retirement schedules differ. These unadjusted comparisons cannot measure reliability or establish the cause of a descent.

## 3. Timing and altitude sensitivity

We moved all three dates earlier together by zero through seven days. At each shift we tested every integer altitude from 380 through 420 km. The 328 comparisons are exploratory and share observations. They cannot be treated as independent experiments or extrapolated to other months.

- The share under five rose in every combination. The smallest rise occurred at 384 km with a seven-day shift. It was 67/176 minus 71/238, about 8.24 percentage points.
- Counts at least doubled in 52 combinations. At 400 km with a seven-day shift, they fell from 279 to 258.
- At 400 km on the original dates, requiring a net drop of at least 20 km leaves 189 and 382 crossings.

See the [complete grid](results/grid.csv), [date shifts](results/date_sensitivity.csv) and [height and minimum-drop checks](results/height_sensitivity.csv).

## 4. Orbital periods as a cross-check

For each main date, NORAD ID and feed, we used the record with the most recent EPOCH. The active feed supplies standard general perturbations (GP) elements. The starlink-supgp feed supplies CelesTrak’s fits to published SpaceX ephemerides. We divided 1,440 minutes by MEAN_MOTION in revolutions per day to obtain the orbital period.

All 606 satellites had shorter periods in both products over the interval in which they crossed. Their names and international designators matched. A separate test counted changes from a period above 92.5 minutes to that value or less. It found 191 and 417 crossings in the standard feed, and 181 and 417 in the supplemental feed. This period threshold is only an approximation to the height threshold. These products share sources, so the comparison checks consistency without providing independent observations. See [period_sensitivity.csv](results/period_sensitivity.csv).

## 5. Tracing a separate group of 904 satellites

The [GCAT](SOURCES.md#object-status) snapshot for 20 December yielded 907 records with a name beginning with “Starlink ”, a Type beginning with P and containing R in position eight, and ExpandedStatus equal to “In Earth orbit”. SATCAT already listed reentry dates for [three of these](results/excluded.csv) (NORAD 48586, 48596 and 48604). The other 904 matched by NORAD ID, international designator and name, ignoring the DTC suffix when comparing names.

This selection depends on end-of-study status. It excludes satellites that had already reentered. Classifications can change, so a satellite’s 20 December status cannot establish its status on earlier dates. This group includes 413 of the 414 later crossings. GCAT assigned the remaining one, STARLINK-1482, the code M.

- [Heights](results/heights.csv) cover 904 spacecraft on 39 available dates, giving 35,256 observations. No manifests were available for 2 and 3 December. The chart leaves a gap, without interpolation. Some adjacent snapshots repeat values, including 19 and 20 December for this group. [Daily summaries](results/daily.csv) give medians and counts.
- [Individual records](results/satellites.csv) show 777 dropped at least 10 km and 608 dropped at least 20 km from 10 to 30 November. [Launch-year totals](results/years.csv) refer to this group only.
- [Orbital elements](results/motion.csv) give each epoch and mean motion. Both feeds showed rising mean motion for all 777. Four supplemental records had [different international designators](results/id_differences.csv) while retaining matching NORAD IDs and names. Excluding all four leaves 775 of 900 with drops of at least 10 km.
- Outside this group, another 277 satellites matched across all three dates and had already dropped at least 10 km by 30 November. A drop alone cannot identify participation in a deorbit programme.

The [summary](results/summary.json) reports net_pre over the first 20 days and net_40 over the full 40 days. For each threshold, the three values give the count at or below it on 30 November, the count at or below it on 20 December, and the later downward crossings with a drop of at least 10 km in the first interval.

## 6. A selection based on starting altitude

A third calculation starts with the 9,494 spacecraft at 450–490 km inclusive on 10 November. Three lacked a complete set of heights. Among those matched on all three dates, 372 were at or below 400 km on 20 December. All 372 appear in the group of 904 above. Of these 372, 355 had dropped at least 10 km by 30 November. This test uses a restricted starting band over 40 days.

## 7. Reproduce the analysis

Run from the repository root with Python 3.10 or later and assertions enabled. All dependencies are in the standard library.

~~~sh
python3 check.py
~~~

The offline check verifies [SHA256SUMS](SHA256SUMS), performs a second tally with integer comparisons and SQLite joins on the three complete catalogues, and compares the NORAD ID sets for each interval. It reruns [audit.py](audit.py) and [flows.py](flows.py) in temporary storage and checks all 14 files byte for byte. [verify_grid.py](verify_grid.py) independently counts the range of integer thresholds crossed by each spacecraft and computes age in completed calendar years. [assemble.py](assemble.py) rebuilds the HTML and SVG for byte comparison.

To keep regenerated tables in a local directory named recalculated, run both commands.

~~~sh
python3 flows.py
python3 audit.py
~~~

To rebuild the offline report and README figure from the checked-in results, run the following command. The HTML embeds its dataset and scripts. The PDF was printed from this file in Chromium using A4, background graphics and no browser headers or footers. Browser versions and fonts can change the PDF bytes.

~~~sh
python3 assemble.py
~~~

### Optional comparison with complete daily releases

[Provenance](input/provenance.json) records URLs and SHA-256 values for the unabridged sources. The three main SATCAT and three main GP files are included unchanged. Files starting with selected- retain the original lines for the group of 904. Files starting with shift- retain Starlink records needed for the shifted dates. Both kinds of excerpts were recompressed. The archive comparison verifies original files against release manifests and compares extracted lines after decompression. Manifest links were checked separately for 10 November–1 December and 4–20 December. We have no independent signature attestation.

To fetch the original DODGE files missing from the local package and compare the excerpts, run the commands below with a network connection. The script uses the included historical GCAT snapshot because the live version changes. Availability of external archives can change.

~~~sh
python3 fetch_archives.py
python3 flows.py --raw full
python3 audit.py --raw full
~~~

See [Sources and credits](SOURCES.md) for data attribution, field references and reporting on the announcement.
