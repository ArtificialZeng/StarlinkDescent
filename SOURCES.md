# Data sources and credits

All dates are UTC. The analysis covers 10 November through 20 December 2026.

## Orbital data

The satellite catalogue and orbital elements come from [CelesTrak](https://celestrak.org/), Dr T. S. Kelso, via [Gautam Khosla’s DODGE daily archive](https://github.com/GautamTalksDev/dodge/releases). See the [SATCAT field definitions](https://celestrak.org/satcat/satcat-format.php), [supplemental elements](https://celestrak.org/NORAD/elements/supplemental/) and [CelesTrak usage policy](https://celestrak.org/usage-policy.php). Rights to third-party data remain with their respective holders.

The three main releases are [10 November](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-11-10), [30 November](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-11-30) and [20 December](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-12-20). [Provenance](input/provenance.json) records source URLs and SHA-256 digests for the complete original files. The [manifests](input/manifests/) are included. The other dates use compressed row selections for this study.

## Object status

Data from [GCAT, J. McDowell](https://planet4589.org/space/gcat/), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [object type codes](https://planet4589.org/space/gcat/web/intro/type.html) and [current catalogue fields](https://planet4589.org/space/gcat/web/cat/curcols.html). The [archived TSV](input/currentcat.tsv.gz) was updated at 22:44:58 UTC on 20 December 2026. The only change to that file was gzip compression. This study filtered, cross-matched and summarised those records in its results and figures. The live catalogue changes over time.

## Context and previous reporting

[Starlink’s announcement](https://x.com/Starlink/status/2127899959060222013) was quoted by [Space.com](https://www.space.com/space-exploration/satellites/spacex-is-bringing-1-000-of-its-starlink-satellites-back-down-to-earth). The analysis used the quoted text to check the announcement and [Starlink’s explanation of constellation altitudes](https://space-safety.starlink.com/docs/space-safety-articles/constellation_altitudes/) for the altitude bands and service-life definition.

[AerospaceQuant](https://aerospacequant.com/news/spacex-commands-1000-starlink-satellites-to-deorbit-under-new-safety-rule/) covered the status of the constellation. [Storible](https://storible.com/791-satellites-rocket-stages-fell-back-to-earth-2026/) examined reentries and satellite lifetimes. This study asks how the age mix of satellites crossing a fixed altitude changed across two consecutive periods and how far those satellites had already descended.
