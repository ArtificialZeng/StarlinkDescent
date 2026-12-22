# 星链卫星降轨调查

[English](README.md) · [简体中文](README.zh-CN.md) · [研究目录](https://github.com/ArtificialZeng/ArtificialZeng/blob/main/README.zh-CN.md)

**向下穿过 400 公里线的星链卫星中，升空未满五年的占比从 34.9% 升至 66.9%。** 2026 年 11 月 30 日至 12 月 20 日，共有 414 颗卫星由 400 公里以上降至该高度或以下，其中 277 颗升空未满五年。前一个二十天窗口中，192 颗里有 67 颗未满五年。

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
