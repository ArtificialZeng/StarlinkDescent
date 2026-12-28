# 星链卫星降轨调查

[English](README.md) · [简体中文](README.zh-CN.md) · [研究目录](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/README.zh-CN.md)

## 公开数据研究记录

**1 个专题 · 2 条记录** · [总索引](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/research/README.zh-CN.md#field-starlinkdescent)

| 专题 | 一项报告结果 | 记录 |
|---|---|---|
| [载荷处置、活跃质量与数量](studies/OrbitalIndicators/README.zh-CN.md) | 欧洲航天局 2026 年两版报告中，特定低轨载荷五年处置成功率的十年区间上限从 65% 改为 35%。 | [222](studies/OrbitalIndicators/README.zh-CN.md#r222) · [235](studies/OrbitalIndicators/README.zh-CN.md#r235) |

这些记录由 Gemini（Carbon，High）依据公开资料整理，发布时未独立复算。部分记录使用同一批数据，或转述所引文献的研究结果。

## 星链卫星下穿 400 千米高度

**向下穿过 400 公里线的星链卫星中，升空未满五年的占比从 34.9% 升至 66.9%。** 2026 年 11 月 30 日至 12 月 20 日，共有 414 颗卫星由 400 公里以上降至该高度或以下，其中 277 颗升空未满五年。前一个二十天窗口中，192 颗里有 67 颗未满五年。

**其中多数不是最老的一代。** 后一窗口的 414 颗中，**362 颗（87.4%）** 发射于 2021 年 9 月 14 日或以后，也就是[整批配备激光链路的卫星](https://spaceflightnow.com/2021/09/14/spacex-launches-first-full-batch-of-laser-equipped-starlink-satellites/)开始升空之后。[查看计数与局限](#降下来的是最老的卫星吗)

**仅靠老卫星，凑不齐公告要退役的数量。** 星链 12 月 1 日宣布退役约 1,000 颗。公告前一天，2021 年 9 月 14 日之前发射的卫星只剩 **537 颗**在轨。[查看计数](#老卫星够-1000-颗吗)

[中文双页报告](report.zh-CN.pdf) · [下载中文交互图](https://github.com/ArtificialZeng/StarlinkDescent/raw/refs/heads/main/report.zh-CN.html) · [逐颗查阅 606 条穿越记录](results/crossings.csv)

![两个二十天窗口的卫星年龄构成](crossings.svg)

## 历史目录中的有效载荷

以下四个专题分别考察时间窗、逐日记录、历年计数和载荷身份。单凭衰减日期无法判断落地地点。

| 专题 | 代表性发现 | 记录 |
| --- | --- | --- |
| [跨越世界时午夜的再入窗口](studies/ReentryWindows/README.zh-CN.md) | 严格限定为航天器本体、且时间窗口不跨 UTC 午夜时，记录覆盖连续 6 天。放宽口径后覆盖 12 天。 | [1](studies/ReentryWindows/README.zh-CN.md#r054) |
| [每天都有载荷衰减记录吗？](studies/DecayCalendar/README.zh-CN.md) | 2025 年有 343 天出现载荷衰减记录，其中 90 天只有星链。排除星链后剩 253 天，最长连续段从 95 天缩短至 16 天。仅看星链，有 287 天留下记录。 | [7](studies/DecayCalendar/README.zh-CN.md#r059) |
| [把星链的 671 条记录放进卫星编目史](studies/PayloadHistory/README.zh-CN.md) | 2025 年星链和 2023 年全球有效载荷的轨道衰减条目均为 671 条。2024 年全球有 1,085 条，超过星链这项数字。 | [4](studies/PayloadHistory/README.zh-CN.md#r077) |
| [2024 年升空的卫星为何标着 1998 年？](studies/StationDates/README.zh-CN.md) | 按 NORAD 编号配对 390 条记录，GCAT 中 371 条可读出发射年份，全部比 CelesTrak 的 1998 年晚 13 至 26 年。另有 19 条年份待定。 | [4](studies/StationDates/README.zh-CN.md#r079) |

[按学科浏览全部 103 条记录](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/research/README.zh-CN.md) · 各条结果沿用相应专题的适用条件，归档时未独立复算。

## 从穿越轨道高度到目录日期

| 专题 | 主要发现 | 证据 |
| --- | --- | --- |
| [再入目录](studies/ReturnLedger/README.zh-CN.md) | 固定 53 个日期，以后期快照的 136 条载荷记录为参照，同日快照按编号和日期匹配 **4 条**，七天后匹配 **134 条**。快照时刻不一。 | [数据](studies/ReturnLedger/paired_lags.csv) · [离线报告](https://github.com/ArtificialZeng/StarlinkDescent/raw/refs/heads/main/studies/ReturnLedger/ReturnLedger.html) |

目录研究覆盖不同运营方的地球轨道载荷，记录中的衰减日期无法确定碎片落地时间。下文 400 公里研究单独考察高度变化。

## 怎样理解这次变化

**年龄构成和穿越概率回答的是两个问题。** 11 月 30 日仍高于 400 公里的匹配卫星中，较年轻组有 277 / 9,575 颗穿越，约为 2.9%。较老组有 137 / 379 颗穿越，约为 36.1%。两个组的起始高度、硬件与退役安排可能不同。

**换日期后，穿越数量未必翻倍。** 各日期提前一周，数量由 279 降至 258。41 个高度阈值和 8 组日期的 328 次重叠比较中，只有 52 次至少翻倍。未满五年的占比在全部 328 次比较里都上升，最少上升 8.2 个百分点。

**越过高度线无法认定重返大气层或卫星故障。** 后一窗口的 414 颗中，396 颗在 11 月 10 日至 30 日已经下降至少 10 公里。公开声明没有列出完整编号，无法逐颗认定它们属于某项退役计划。

## 降下来的是最老的卫星吗？

[媒体报道](https://morningoverview.com/spacex-is-steering-about-1000-starlink-satellites-into-a-controlled-fall-back-to-earth/)引述的分析师认为，星链最可能退役的是没有激光链路的最老一批 V1 卫星。SpaceX 没有公布型号。穿过 400 公里线的卫星呈现出不同的构成。

![两个二十天时段内按发射季度统计的穿越数量。2021 年 9 月 14 日或以后发射的卫星先占 192 颗中的 67 颗，后占 414 颗中的 362 颗。](launch-generation.zh-CN.svg)

| 2026 年时段 | 穿越 400 公里 | 2021 年 9 月 14 日或以后发射 | 占比 |
| --- | ---: | ---: | ---: |
| 11 月 10 日至 30 日 | 192 | 67 | 34.9% |
| 11 月 30 日至 12 月 20 日 | 414 | 362 | **87.4%** |

**它们未必属于公告所指的那一批。** 362 颗中有 **345 颗在 11 月 30 日前已下降至少 10 公里**，早于[星链 12 月 1 日的公告](https://www.space.com/space-exploration/satellites/spacex-is-bringing-1-000-of-its-starlink-satellites-back-down-to-earth)，可能是这次退役较早开始的一部分，也可能属于另一次退役。

- 这里用发射日期代表卫星世代。目录没有标明哪些卫星的激光链路能正常工作。
- 分界日期是看过数据后选定的。两个样本中都没有 2021 年 5 月 27 日至 9 月 13 日之间发射的卫星。
- 更老的卫星可能在其他时间穿过 400 公里，这一构成不代表全部退役卫星。

[`python3 launch_generation.py`](launch_generation.py) · [`python3 draw_launch_generation.py`](draw_launch_generation.py) · [PNG 图片](launch-generation.zh-CN.png)

## 老卫星够 1,000 颗吗？

不够。2026 年 11 月 30 日，也就是公告前一天，2021 年 9 月 14 日之前发射的星链仍有 **537 颗**在轨，其中 **318 颗**已处于 400 公里或以下。即使这些卫星全部属于退役计划，约 1,000 颗中仍有约 **460 颗**只能来自更晚的发射。

![公告要退役约 1,000 颗。仍在轨的老卫星共 537 颗：400 公里或以下 318 颗，400 至 450 公里 160 颗，450 公里及以上 59 颗。](retirement-gap.zh-CN.svg)

**许多较新的卫星在公告前就开始下降。** 11 月 30 日之后穿过 400 公里的 362 颗较新卫星中，有 343 颗在 11 月 10 日至 16 日高度变化不超过 1 公里。到 11 月 17 日，首批 26 颗已下降至少 3 公里。到 11 月 29 日，这一数量达到 331 颗。

![这 343 颗卫星的高度。中位数在 11 月 19 日前保持 471 公里，12 月 20 日降至 381 公里。](retirement-start.zh-CN.svg)

- 老卫星仍可能占 1,000 颗中的一半以上。这项计数只能排除“全部是老卫星”。
- 星链没有公布卫星编号，因此无法认定这 343 颗属于那 1,000 颗。
- 这 343 颗是按“截至 12 月 20 日已降到 400 公里或以下”选出的，不代表所有较新的卫星。
- 公告原文称正在指令（commanding）卫星离轨，提前开始与此并不矛盾。

[`python3 retirement_count.py`](retirement_count.py) · [`python3 draw_retirement.py`](draw_retirement.py) · PNG 图片：[计数](retirement-gap.zh-CN.png)、[高度](retirement-start.zh-CN.png)

## 复算和资料

从仓库根目录运行，使用 Python 3.10 或更新版本，无需联网。

~~~sh
python3 check.py
~~~

脚本核验原始数据、英文报告和结果文件，使用 SQL 重计卫星编号，并以第二种算法复核 328 次比较。中文文件是配套阅读版本。

[研究方法](METHODS.md) · [来源与许可](SOURCES.md) · [时间窗口](results/date_sensitivity.csv) · [高度阈值](results/height_sensitivity.csv) · [全部组合](results/grid.csv)

轨道数据来自 [CelesTrak](https://celestrak.org/) 经 [DODGE](https://github.com/GautamTalksDev/dodge/releases) 归档。卫星状态来自 [J. McDowell 的 GCAT](https://planet4589.org/space/gcat/)，遵循 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。日期使用 UTC。

## 变化是否来自单次发射？

每次剔除 109 个发射批次中的一个，未满五年占比的增幅始终在 **28.34 至 36.68 个百分点**。按窗口末年龄计算，全样本增幅为 32.01 个百分点。若按窗口初年龄计算，增幅为 42.64 个百分点，原因是第二个窗口内有 44 颗卫星满五年。结论只描述穿越样本。

[`python3 launch_batches.py`](launch_batches.py)
