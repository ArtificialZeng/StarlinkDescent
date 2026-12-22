# 一条记录改变了天平

[English](README.md) · [双语交互报告](ReturnLedger.html#zh) · [历年统计](annual.csv) · [17 项定义与检查](definitions.csv) · [历史档案](snapshot_totals.csv)

**2026 年 12 月 2 日，公开卫星目录中的两组记录只差一条。** 从 2023 年元旦算起有 3,670 条，此前共有 3,669 条。前一天的目录里，近期还少 5 条。两版之间新增 6 条，其中 5 条标注的衰减日期早于 12 月 2 日。

统计限于 CelesTrak 目录中以地球为中心、类型为载荷、轨道类型为 IMP 且有衰减日期的记录。这不包括所有返回地球的飞行器。IMP 标记也不能证明残骸抵达地面。

## 换一种分类，结论可能反转

| 数据来源与选择条件 | 2023 年前 | 2023 年起 | 近期占比 |
|---|---:|---:|---:|
| CelesTrak 载荷，IMP | 3,669 | 3,728 | 50.4% |
| 同上，另计着陆 LAN | 4,034 | 3,776 | 48.3% |
| 所有地球 IMP 对象，含碎片和火箭体 | 27,915 | 7,518 | 21.2% |
| GCAT 的 S 编号载荷，R 或 D | 3,038 | 3,765 | 55.3% |
| GCAT 的 S 编号载荷，R、D、AR 或 L | 4,612 | 3,838 | 45.4% |

两套当期目录均在 2026 年 12 月 21 日 UTC 取得。最新入选日期为 12 月 20 日，2026 年数据尚未覆盖全年。2023 年分界是在查看数据后选定的。本项探索性分析未主张首次发现或统计显著。

* 把 [CelesTrak 下载表](https://celestrak.org/satcat/)中符合条件的 7,397 条记录按衰减日期排序，中间一条是 2023 年 1 月 16 日。按这版目录回算，近期总数在 12 月 1 日追平，12 月 2 日反超。
* 另复算[75 份历史目录](snapshot_totals.csv)，覆盖 2026 年 10 月 6 日至 12 月 20 日，缺 12 月 3 日。早期总数在 75 版中均为 3,669。近期数在 [12 月 1 日版](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-12-01)为 3,664，[12 月 2 日版](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-12-02)为 3,670，[12 月 4 日版](https://github.com/GautamTalksDev/dodge/releases/tag/day-2026-12-04)为 3,671。五个关键附件逐个核对了 GitHub 提供的 SHA-256，12 月 2 日附件上传于 UTC 21:41:49。其余版本核对存档清单。它们都是同一来源在不同时间的快照。[五版变化](archive_tests.csv)
* 改为逐日滚动四年窗口，计入指定日，不含四周年前的同月同日。从 1966 年起逐日检查，1970 年 12 月 23 日近期占比降至一半，下次超过一半是在 **2026 年 7 月 3 日**，当天回算为 3,486 比 3,484。不能确定当时的目录是否已经反映这个结果。[滚动变化](turns.csv)
* 当前下载表的领先幅度只有 59 条。如果一侧净修订 59 条就可能追平。跟踪能力、发射规模、在轨时长、分类与后续补录都会影响数量。

## 星链解释了多少

近期 3,728 条中有 1,653 条的名称以 STARLINK 加连字符或空格开头。两期均剔除这些名称后，近期占比变成 37.8%。其他名称只表示未匹配这个前缀，无法据此确认运营方。

另外比较两个等长的 1,450 天，分别是 2019 年元旦至 2022 年 12 月 20 日，以及 2023 年元旦至 2026 年 12 月 20 日。总数由 683 增至 3,728，其他名称由 426 增至 2,075。两期相差 3,045 条，其他名称贡献 1,649 条，约 **54.2%**。这项计算只分解样本数量的变化。

## 数量与质量

[GCAT](https://planet4589.org/space/gcat/) 中同一载荷可能有多个飞行阶段。本分析合并标准表、扩展表和后续事件表，选择 Earth、类型以 P 开头、编号以 S 开头以及结束状态为 R 或 D 的记录。R 表示自然衰减，D 表示主动离轨，见[状态说明](https://planet4589.org/space/gcat/web/intro/phases.html)。每个入选的 JCAT 编号只计一次，程序检查唯一性。若只取初始阶段会漏掉 337 条。辅助表 A、非标准载荷 PX、缺少数字编号及日期带问号的记录另作对照。

近期 3,765 个对象占 6,803 个对象的 **55.3%**，目录干质量合计约 846 吨，占全期约 3,878 吨的 **21.8%**。早期有五条干质量记为零。GCAT 把 3,423 条标记为估算值。若两组估算值分别向相反方向浮动 20%，近期占比在 17.7% 和 26.4% 之间。这两个情景不能当作置信区间。[干质量](https://planet4589.org/space/gcat/web/cat/cols.html)不含附着对象的质量，不能据此估算实际再入质量、地面撞击、大气排放或风险。[质量敏感性](dry_sensitivity.csv)

两套目录共享部分信息。按明确提供的数字编号匹配，CelesTrak 早期 3,669 条 IMP 中有 948 条对应 GCAT 着陆，近期 3,728 条中只有 4 条。合计有 366 条 IMP 在本次选取的 GCAT 状态表里未匹配到。编号缺失、收录范围与分类均可能造成差异。[交叉表](crosswalk.csv)

## 离线复算

本地打开 ReturnLedger.html 可切换中文。解压后在目录内用 Python 3.10 或以上版本运行以下命令，保留断言，无需网络和第三方包。

~~~sh
python3 verify.py
python3 recount.py
python3 snapshots.py
python3 render.py
python3 check_files.py
~~~

前两条分别用 Python 和 SQL 复算。daily.csv 按衰减日期、中心、类型、轨道类型与名称分组，汇总时须累加 count。gcat.csv 按年份及分类汇总，dry_g 已经是该行合计克数。archive_counts.csv 包含五份档案的逐日分布。按编号验证两版增删需要原始压缩包。

联网执行 `python3 archive.py --download` 可用 curl 下载并复算五个关键档案，程序核验 [releases.csv](releases.csv) 的散列值。如需核对全部 75 个历史附件，将 [DODGE](https://github.com/GautamTalksDev/dodge/releases) 对应的 satcat-YYYY-MM-DD.csv.gz 放到 archives 文件夹，再执行 `python3 snapshots.py --all archives`。离线包已含汇总结果。

[sources.csv](sources.csv) 列出当期目录的原始文件名、地址及 SHA-256。只有取得散列相符的原件，才可执行 `python3 build_data.py` 和 `python3 recount.py --raw` 重做原始数据提取。上游会持续更新，新版文件不能取代这一版存档。请遵循 [CelesTrak 使用说明](https://celestrak.org/usage-policy.php)。

卫星目录来自 CelesTrak 和 T. S. Kelso，参见[字段说明](https://celestrak.org/satcat/satcat-format.php)。历史存档由 Gautam Khosla 的 DODGE 提供。GCAT 数据来自 J. McDowell，planet4589.org，© 2020–2026，[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。本分析对资料做了筛选、匹配、分类、统计和可视化，未经数据方背书。

## 目录上的空白日期后来如何变化

12 月 21 日下载的 CelesTrak 目录中，地球载荷 IMP 记录最长连续覆盖 **95 天**，从 2025 年 3 月 5 日至 6 月 7 日。剔除名称以 STARLINK 加连字符或空格开头的记录后，最长为 30 天。[75 份目录快照](snap_metadata.csv)的两段起止日期均相同。它们也一致显示，2025 年有 343 天存在载荷记录，剔除上述名称后是 251 天。12 月 21 日下载版中，2022 年 9 月 27 日至 2026 年 12 月 20 日期间，相邻两个有记录的日期间隔最多七天。

最近几日更容易变化。以 12 月 20 日的归档为对照，要求**对象编号和目录日期同时一致**。取 2026 年 10 月 6 日至 11 月 30 日共 56 天，保留六个比较时点都有文件的 53 天，其中五天在对照表中也没有记录。75 份快照文件名的日期均与 GitHub 附件的 UTC 创建日期一致。

| 快照日期比目录日期晚几天 | 编号和日期同时匹配 | 当时空白、后来有记录的天数 |
| ---: | ---: | ---: |
| 0 | 4 / 136 | 47 |
| 1 | 49 / 136 | 19 |
| 2 | 112 / 136 | 3 |
| 3 | 122 / 136 | 2 |
| 7 | 134 / 136 | 0 |
| 14 | 136 / 136 | 0 |

早期快照可能出现不同的编号或日期。例如，隔两天的快照合计 115 条，只有 112 条与对照表相符。对照快照本身仍可修订。不同文件创建时刻不同，有时 UTC 当天还未结束。这里衡量的是各文件在当时能查到的内容，无法据此测量实际再入到报告的时长，也不能确认残骸到达地面。

[各快照跨度](snapshot_runs.csv) · [时间对照](paired_lags.csv) · [逐日结果](paired_calendar.csv) · [匿名编号](event_sets.csv)

运行 `python3 calendar_check.py` 离线核验。若需从原档重建，将[附件清单](snap_metadata.csv)所列 75 份 SATCAT 压缩文件放在同一个目录，执行 `python3 raw_pairs.py /path/to/folder` 校验附件摘要并重建配对结果。匿名编号仅用于此摘录。来源为 [CelesTrak 卫星目录](https://celestrak.org/satcat/)及 [Dodge 逐日归档](https://github.com/GautamTalksDev/dodge/releases)。
