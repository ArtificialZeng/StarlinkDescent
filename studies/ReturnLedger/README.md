# The day the payload ledger tipped

[简体中文](README.zh-CN.md) · [Interactive report](ReturnLedger.html) · [Annual series](annual.csv) · [17 definitions and checks](definitions.csv) · [Archive dates](snapshot_totals.csv)

On **2 December 2026**, an archived satellite catalog showed 3,670 qualifying records dated since 1 January 2023. It showed 3,669 in all prior years combined. The previous archive was five short. Six records entered the selection between files, five with dates earlier than 2 December. The date of an update and the dates on the underlying records can differ.

The result concerns Earth payloads with a recorded decay date and CelesTrak’s **IMP** orbit type. It does not count all returns to Earth. It gives no evidence that material reached the ground. Separate definitions tell different stories.

## A difference that fits inside one update

| Source and definition | Before 2023 | Since 2023 | Recent share |
|---|---:|---:|---:|
| CelesTrak payloads, IMP | 3,669 | 3,728 | 50.4% |
| Same selection plus LAN landings | 4,034 | 3,776 | 48.3% |
| All Earth objects with IMP, including debris | 27,915 | 7,518 | 21.2% |
| GCAT S payloads, R or D | 3,038 | 3,765 | 55.3% |
| GCAT S payloads, R, D, AR or L | 4,612 | 3,838 | 45.4% |

We obtained both contemporary catalogs on 21 December 2026 UTC. The latest selected date is 20 December. The 2026 bar covers a partial year. Selection of the 2023 boundary followed examination of the data. This is an exploratory catalog audit. No claim of discovery priority or statistical significance is made.

* In the [21 December download](https://celestrak.org/satcat/), the middle of 7,397 selected records sorted by decay date is 16 January 2023. The recent and earlier counts tie on 1 December and cross on 2 December. This is a reconstruction from the latest dates.
* [75 dated snapshots](snapshot_totals.csv) of the same source cover 6 October through 20 December 2026, except 3 December. In each, the earlier count was 3,669. [1 December](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-12-01) had 3,664 recent entries. [2 December](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-12-02) had 3,670. [4 December](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-12-04) had 3,671. These are archived copies of the catalog, not independent observations. We checked five release assets against GitHub SHA-256 digests, including the 2 December file uploaded at 21:41:49 UTC. The remaining files were checked against archive manifests. [Five-file comparison](archive_tests.csv)
* A trailing four-year window counts records after the same calendar day four years earlier through the chosen date. In a daily scan from January 1966, its share fell to half on 23 December 1970, then next rose above half on **3 July 2026** at 3,486 versus 3,484. We have not established when observers could first have seen that rolling result. [Changes](turns.csv)
* The crossing is narrow. A net revision of 59 records to one side would remove the lead in the 21 December download. Extending the comparison to landings reverses the result. Record counts can reflect tracking coverage, launch volume, time in orbit, classification and later corrections.

## What about Starlink?

Names beginning with STARLINK followed by a hyphen or space account for 1,653 of the 3,728 recent records. Excluding those names in both periods lowers the recent share to 37.8%. We did not infer the operator of other objects.

Over two equal 1,450-day spans, 1 January 2019–20 December 2022 and 1 January 2023–20 December 2026, total qualifying records rose from 683 to 3,728. Other names rose from 426 to 2,075. They account for 1,649 of the 3,045 additional records, **54.2%**. This is an arithmetic decomposition of a selected sample.

## Count and mass

[GCAT](https://planet4589.org/space/gcat/) describes more flight phases than a single catalog row. We used Earth records with type starting with P, S identifiers in the standard and extended catalogs, and R or D endings in the main and subsequent event files. R is natural decay and D is active deorbit in [GCAT’s classification](https://planet4589.org/space/gcat/web/intro/phases.html). We count each matching JCAT identifier once and assert uniqueness. First phases alone miss 337 R or D records. The alternate A series, PX payload types, records without numeric Satcat identifiers, and dates marked uncertain are tested separately in the sensitivity table.

GCAT’s 3,765 recent objects account for **55.3% of objects and 21.8% of catalog dry mass**, about 846 of 3,878 tonnes. Five earlier records list zero. GCAT flags 3,423 dry masses as estimates. Change the flagged values by 20% in opposite directions in the two periods and the recent share ranges from 17.7% to 26.4%. These scenarios are not confidence bounds. [Dry mass](https://planet4589.org/space/gcat/web/cat/cols.html) excludes attached objects. It cannot establish actual reentry mass, ground impacts, emissions, exposure or risk. [Stress test](dry_sensitivity.csv)

Catalogs share information. We joined by explicit numeric Satcat identifiers where available. Of 3,669 earlier CelesTrak IMP records, 948 match GCAT L, compared with 4 of 3,728 recent records. A total of 366 IMP records have no match in our selected GCAT status table. Missing IDs, different scope and different classifications all matter. [Matching matrix](crosswalk.csv)

## Reproduce

Open ReturnLedger.html locally for the bilingual interactive report. To check the included summaries, run Python 3.10 or later in this directory with assertions enabled. No packages or network are required.

~~~sh
python3 verify.py
python3 recount.py
python3 snapshots.py
python3 render.py
python3 check_files.py
~~~

The first two scripts use independent Python and SQL calculations. The table daily.csv groups SATCAT entries by decay date, center, object type, orbit type and name prefix. Always sum count. The table gcat.csv groups objects by year and classification. Its dry_g column is already a sum in grams. archive_counts.csv contains five date distributions. The ID-level change counts require the original compressed files.

For full replay of the five anchor files use `python3 archive.py --download`. This requires curl, verifies the hashes in [releases.csv](releases.csv) and leaves the original files under archives/. For the optional 75-file replay place the original satcat-YYYY-MM-DD.csv.gz assets from the [DODGE releases](https://github.com/GautamTalksDev/dodge/releases) together and run `python3 snapshots.py --all archives`. Verify.py and snapshots.py already check the packaged aggregate tables offline.

For the raw modern catalogs, [sources.csv](sources.csv) gives file names, source URLs and frozen SHA-256 values. Run `python3 build_data.py` and `python3 recount.py --raw` only with matching originals. Both catalogs are mutable. A newer download can differ and is not a reproduction of this snapshot. Keep future versions separately. Observe [CelesTrak’s usage policy](https://celestrak.org/usage-policy.php).

Data courtesy of CelesTrak, Dr T. S. Kelso. See [field definitions](https://celestrak.org/satcat/satcat-format.php). DODGE archives by Gautam Khosla. Data from J. McDowell, planet4589.org, © 2020–2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Source rows were filtered, joined, converted to counts and dry mass summaries and visualized. No provider endorsement is implied.

## How quickly does a date fill in?

The 21 December CelesTrak download contains at least one Earth payload IMP record on **95 consecutive dates**, 5 March through 7 June 2025. The longest run excluding names beginning with STARLINK followed by a hyphen or space was 30 days. All 75 [archived versions](snap_metadata.csv) give the same two runs. They also agree that 343 days of 2025 had a record, or 251 without those names. In the December 21 download, no two consecutive recorded payload dates between 27 September 2022 and 20 December 2026 were more than seven days apart.

Recent dates are much less stable. We compared payload identifiers **and the recorded decay date** against the 20 December archive. The observation period contains 56 dates from 6 October through 30 November 2026. Omitting dates without all six comparison files leaves 53 dates, including five with no matching record in the reference. The snapshot-day labels and UTC file creation dates agree for all 75 releases.

| Snapshot label after the catalog date (days) | Same identifiers and dates as the reference | Blank dates with records later |
| ---: | ---: | ---: |
| 0 | 4 of 136 | 47 |
| 1 | 49 of 136 | 19 |
| 2 | 112 of 136 | 3 |
| 3 | 122 of 136 | 2 |
| 7 | 134 of 136 | 0 |
| 14 | 136 of 136 | 0 |

The early files can contain different identifiers or dates. At two days, 115 entries appear and 112 match. The reference is another snapshot subject to revision. Files were created at different hours, including before the UTC day ended. This is a test of what was visible in each file. It cannot measure a reporting delay from the physical event or say that material reached the ground.

[All date runs](snapshot_runs.csv) · [Lag comparisons](paired_lags.csv) · [Daily counts](paired_calendar.csv) · [Anonymous entry keys](event_sets.csv)

Run `python3 calendar_check.py` offline to check the date series, local keys and all lag comparisons. For a raw replay, place the 75 compressed SATCAT files named in [the release inventory](snap_metadata.csv) in one folder and run `python3 raw_pairs.py /path/to/folder`. This checks the GitHub asset digests and rebuilds the entry keys, paired days and summary. The integer keys are internal to this extract. The underlying [CelesTrak catalog](https://celestrak.org/satcat/) was preserved in [Dodge daily releases](https://github.com/GautamTalksDev/dodge/releases).
